# Audit of the claim through order 64

Michael Devine's [paper, Lean supplement and split certificate](https://github.com/MichaelDevine/mathematics/tree/1365fc57d24f5aab1fe262d785e8c93c63ffefce/erdos-gyarfas)
are attached to the author's [record](https://doi.org/10.5281/zenodo.25368473).
All checks here use the GitHub snapshot at `1365fc57d24f5aab1fe262d785e8c93c63ffefce`.
The paper asserts that **every nonempty finite simple graph of minimum degree
at least three on at most 64 vertices** contains a single simple cycle of
length 4, 8, 16, 32 or 64. This includes mixed degrees and smaller orders.

**Update.** The [completed native replay](REPLAY64.md) supersedes the
partial status in checkpoints 005–011. Across batches, Devine's readers
accepted all 194 auxiliary and 1,342 ordinary trees. The reductions and
native implementation remain part of the trust assumptions. The Lean
transfer theorem is conditional and the unrestricted conjecture remains open.

## What was checked

The reduction uses an auxiliary exclusion at total degree deficit at most
two through order 33, together with an exclusion of short circumferences.
A smallest ordinary counterexample up to order 64 would then be
3-connected and have a longest cycle of length at least 23. Minimizing its
edge count also makes the vertices of degree above three independent.
The remaining ordinary calculation must exclude **all** such reduced
counterexamples. The transfer limit is $\min(N,2D-1)$. Here $D=33$ and
$N=64$. The value $2D-1=65$ alone does not establish order 65.

I inspected the two C++ readers, the Python driver, the reductions, and
the Lean hypotheses. In particular, the tree expansion must retain the
least eligible path in any putative completion. The order ceiling is a
budget. The comparison of past choices stops at the historical boundary.
The partner test uses the full preliminary row, before requiring either
arm to be a least ear. At order 64 the rim has length at most 63 since a
64-cycle already suffices. Sums of 64 fail the circumference limit even
without a 64th length bit.

* All 312 parts combined into 10,452,747,976 bytes with SHA-256
  `69f96afd7bb488559f40783f6683f99f92e26783ebc2a939593ff40b931a0736`.
  Checked all eight certificate manifest entries. The author's data-only
  check accepted both complete streams, including every row hash, header
  and decision count. A streaming adapter supplied the ordinary data
  directly from the ZIP to avoid storing a second 18.97 GB copy.
* The unmodified C++17 readers and the author's Python per-tree checker
  accepted the following batches. Replaying a tree checks its branches,
  which checking its hash cannot do.

| Class | Replayed trees | Replayed decisions | Available decisions |
|---|---:|---:|---:|
| Auxiliary | 194 of 194 | 51,564,905 | 51,564,905 |
| Ordinary, initial | 405 of 1,342 | 25,758,415 | 18,968,728,280 |
| Ordinary, resumed | 937 of 1,342 | 18,942,969,865 | 18,968,728,280 |

The initial selection covered all ordinary roots with circumference
through 34. For each
higher circumference I included the first smallest tree by decision count,
all matching row digests, and every tree of at most 50,000 decisions.
The resumed run covered the entire complement of this selection. Parallel
printing interleaved a few auxiliary log lines, so all 15 affected
tree records were replayed separately. For each reader the first valid
root passed, and three altered versions failed as expected, with a missing
decision, an extra decision or an invalid source.
* [check_devine_tables.cpp](check_devine_tables.cpp) independently builds
  all 1,342 ordinary root graphs and enumerates all simple paths from every
  degree-two source there. For 61,239 sources, 37,822,264 initial
  length tests agreed with the reader. For all root budgets and smaller
  budgets, 5,845,310 partner bits agreed with the equivalent inequalities.
  This comparison does not test every descendant graph.
* All 28 Lean manifest entries matched. The 23 library sources compiled
  without edits against this repository's Lean 4.35.0 and Mathlib
  `56a005855ea17e0b0958f73ec801ae140b0a1679`. The 26 printed axiom lists
  involved only `propext`, `Classical.choice` and `Quot.sound` or subsets.
  There were deprecation warnings. I obtained the pinned Lean 4.33.0
  and Mathlib source, but the pinned cache returned HTTP 403 on both
  attempts. The exact pinned rebuild remains unverified.
  `ordinary_transfer_64` explicitly assumes `DefectBound` and
  `ClosesReduced`. `Replay.refute` assumes the relevant coverage
  statements. The native verifiers and search results remain outside Lean.

## A consequence that only uses the auxiliary result

Here is a way to use the smaller computation independently of the much
larger one. Write $D(B)$ for the assertion that every nonempty graph on
at most $B$ vertices with total degree deficit at most two contains a
simple dyadic cycle. A return is a simple path of length $2^k$, $k\ge1$,
joining distinct vertices outside a region $K$ with all internal vertices
in $K$. A return may have length two.

**Boundary-edge deletion lemma.** Assume $D(B)$. Let $K,A$ be disjoint,
with $A$ nonempty and $|K|+1\le B$. Assume that for each $a\in A$,
the graph on $K\cup\{a\}$ has no simple dyadic cycle. Let $m$ count
edges between $K$ and $A$, and measure the deficit $d$ just at the
vertices of $K$, with degrees in $G[K\cup A]$. After deleting **any**
$r$ of the $m$ edges, a return to $A$ still exists if

$$
       d+r+\max(0,3-(m-r))\le 2.
$$

**Proof.** In the remaining graph the deficit at $K$ is at most $d+r$.
A vertex in $K$ with two neighbours in $A$ gives a length-two return.
Otherwise replace $A$ by one vertex $z$. Each vertex in $K$ keeps its
remaining degree, and $z$ has degree $m-r$ because the inside ends are
distinct. The displayed condition gives total deficit at most two.
The forced dyadic cycle must contain $z$. Opening the cycle there and
restoring the two incidences gives a return. Equal outside endpoints
would have given a dyadic cycle on $K$ plus that single endpoint.

[DevineReturn.lean](DevineReturn.lean) proves `OzzyReturn.robust_return`
for the post-deletion graph and its actual deficit, importing Devine's
definitions and lifting tools. The bound on the change in deficit and
the consequences below are written deductions. It does not import or
assume the result of the ordinary order-64 search.

1. In a dyadic-free graph of minimum degree at least three, put $A=V-K$.
   For $|K|\le32$ use $D(33)$. If $m=3$, **each prescribed pair**
   of boundary edges supports a return by deleting the third. If $m=4$,
   any one edge can be forbidden. If $m\ge5$, first find a return,
   then forbid its two boundary edges. This forces **two returns
   with disjoint pairs of boundary edges**. They may share internal
   vertices or outside endpoints. There is no bound on the order of
   the ambient graph.
2. In the [packet 048 minimum](../boundary048/shift/README.md) of order
   $n$, take $B=n-1$ by minimum order. The lemma works at every scale
   when at least two vertices are outside $K$. For a nonempty proper $K$
   with $A=V-K$, both induced sides have deficit at least three, so
   $d+m\ge3$ and $2-d+m\ge3$. For $d=0,1,2$ this gives respectively
   $m\ge3,2,3$. Thus even without deleting an edge there is always a
   return. When $d=0$ all the stronger conclusions in part 1 apply.
   This step requires no computational assumption.
3. At $m=4$ arbitrary two-edge deletion can fail. Take an edge with
   two leaves attached to each end. Put the two central vertices in
   $K$. Erase one leaf edge at each end. The remaining path between
   attached leaves has length three. The contracted deficit is three.

[verify_returns.py](verify_returns.py) tested all 37,771 connected sets
of sizes 1–9 in the four labelled packet 004 bases. It checked 1,885,875
permitted choices of zero, one or two deleted edges. All 37,408 sets
with at least five boundary edges admitted two disjoint boundary pairs.
The hosts have 16-cycles, but the local hypotheses hold on $K$ plus any
single outside vertex, checked by direct path enumeration. No mixed-degree
census or global solution follows. A useful next test in a search is to
reject a small exterior region when all possible returns are blocked
by at most two boundary edges despite the displayed inequality.

## Replay

Set `d` to the absolute path of this research folder and `cert` to
the directory extracted following [the author's instructions](https://github.com/MichaelDevine/mathematics/blob/1365fc57d24f5aab1fe262d785e8c93c63ffefce/erdos-gyarfas/README.md).
The commands below use the extracted streams. This workspace instead
streamed the ZIP for the large data file and saved the selected bodies
for the very same `replay.replay` calls.

    cd "$cert"
    g++ -O3 -std=c++17 check_ordinary_base.cpp -o check_base
    g++ -O3 -std=c++17 check_ordinary_bound.cpp -o check_bound
    python3 replay.py 64 --data-only
    python3 -I "$d/sample_devine.py" "$cert" --list-only
    python3 -I "$d/sample_devine.py" "$cert" --jobs 4
    g++ -O3 -std=c++17 -I. "$d/check_devine_tables.cpp" -o check_tables
    ./check_tables
    python3 -I "$d/verify_returns.py"

The selection script's list-only check reproduced the row digest
`c86eb021531891e661ad37d7158c6f596f355ab0fd4a3e0932040689ed788d47`.
Use `python3 replay.py 64` for a fresh full native run. Our batched
run used the same per-tree checks. We did not run that single command
end to end. For the compact evidence and its verifier see [REPLAY64.md](REPLAY64.md).

For the Lean compatibility check, first build the original repository
as described in [the README](README.md). Use its Lean 4.35.0 on PATH,
set `formal` to the extracted Lean supplement and run from the repository
root. The new file needs Devine's modules and is outside the default build.

    export LEAN_PATH="$formal:$(lake env printenv LEAN_PATH)"
    cd "$formal"
    python3 - <<'PY'
    from pathlib import Path
    from graphlib import TopologicalSorter
    import subprocess
    files = list(Path("OrdinaryEG").glob("*.lean")) + [Path("OrdinaryEG.lean")]
    mods = {str(p.with_suffix("")).replace("/", "."): p for p in files}
    deps = {k: {s.split()[1] for s in p.read_text().splitlines()
                if s.startswith("import OrdinaryEG")} for k, p in mods.items()}
    for k in TopologicalSorter(deps).static_order():
        subprocess.run(["lean", "-o", str(mods[k].with_suffix(".olean")), str(mods[k])], check=True)
    PY
    lean Audit.lean
    lean "$d/DevineReturn.lean"
