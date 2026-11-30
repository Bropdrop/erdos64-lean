ERDOS64 BOUNDARY ATTACK004
30 November2026

This packet records the completed extension of the user's Rule30-to-Erdos64
research. The full Erdos-Gyarfas conjecture remains open. The new conclusions
are ordinary mathematical and computer-assisted proofs for explicit classes;
none is represented as a new Lean proof or a verified literature-first claim.

RESULTS

1. Every finite nonempty simple cubic bipartite graph of order<=70 contains a
   simple C4,C8 orC16. A cubic bipartite counterexample therefore needs>=72
   vertices. This uses a new complete cap35 witness certificate and the
   external O'Keefe-Wong(1980) and Wong(1983) cage theorems.
   Complete proof: BIPARTITE70_PROOF.txt.

2. Every positive finite-sheet K4 cover with abelian monodromy contains a
   simple C4,C8 orC16. The sheet number is unrestricted.
   Proof: covers/ABELIAN_ALL_DEGREES_PROOF.txt.

3. For every finite field F, every |F|-sheet K4 cover whose monodromy action
   is conjugate to a subgroup of AGL(1,F) contains a simple C4,C8 orC16.
   This is one-dimensional affine action over a field; it does not assert
   the same statement for arbitrary AGL(k,p) actions.
   Proof: covers/AFFINE_ALL_FIELDS_PROOF.txt.

4. Connected prime-degree K4 covers with solvable monodromy are excluded.
   At degree13, the remaining target is connected nonsolvable monodromy,
   using the previously published cubic<=48 bound for disconnected covers.
   Proof: covers/PRIME_SOLVABLE_COROLLARY.txt.

5. A portable path-interval criterion rules out partial gadget substitutions
   whenever n7+17*n15>=3*(ntriangle+nunchanged) on a bridgeless cubic base.
   In particular15% H15 or75% H7 substitution suffices, at arbitrary
   locations and port orientations. A separate terminal-component criterion
   handles bridges; the full H7/H15-mixture conclusion was already known in
   the user's work and is not presented as new.
   Proof: gadgets/interval_theorem.txt.

6. The new bound and cover theorems transfer through the recorded subdivision
   certificates. Base0 is closed for all1-35sheet covers, with a cycle in
   {16,32,64,128}. For bases1-3, an induced K4 restriction with abelian or
   the stated affine monodromy always gives a cycle in{16,32,64}.
   Data and checks: base_certificates.json, verify_subdivisions.py.

QUICK REPLAY

From this extracted folder, with Python3 and a C++17 compiler available:

    python3 verify_all.py

The script verifies SHA256SUMS.json when present, rebuilds the independent
cap35 checker, checks both complete certificate streams, verifies the three
cage graphs and their simple16-cycles, checks symbolic identities and all
four small-field cases, replays the complete4394-case degree13 certificate,
checks the subdivisions, and runs the gadget examples and negative controls.
It writes REPLAY_RESULT.json. No network, Sage, Lean, or Python packages are
required. The cap35 streams expand to about314MB in total; allow enough RAM
for two parallel processes and their input buffers.

OPTIONAL REGENERATION

The cap35 certificate generator is included. A direct fresh regeneration is:

    c++ -O3 -std=c++17 -DSIDE=35 cap35_attack/src/generate_triangle_certificate_cap35.cpp -o generate_cap35
    ./generate_cap35 orbit1.cert 1
    ./generate_cap35 orbit2.cert 2

The unchanged alternate DFS is also included:

    c++ -O3 -std=c++17 -DSIDE=35 cap35_attack/src/triangle_root_universal_search.cpp -o triangle_dfs
    ./triangle_dfs

Both original tree traversals and the independent checker agreed exactly:
405331states,55223725proposals,zero completions.
The compressed static streams are primary replay evidence; regenerating
them is not necessary merely to check the supplied proof certificate.

DEPENDENCIES AND ATTRIBUTION

The incidence enumeration and witness format build on Julius Tranquilli's
2026 work (arXiv2608.02675; source commit
67adc92d31d5d1edfbd0a7b845dc232e31c412cd) and Yihan Zhuge's cap34 artifact:
https://zenodo.org/records/21981786 . The latter's supplied independent checker
was rebuilt and both original cap34 streams were replayed successfully before
the extension. Their original archive SHA256 is
b522b84b2b3326d156e2f00238f4f1f6290ff87102c419f1399684cd948603de .
The exact cap34-to-cap35 source diff, original and modified source hashes,
generation logs, verification logs, and new stream hashes are included.
MIT notices and upstream attribution accompany the adapted source files.
The EG70TRI1 header remains the upstream file-format identifier.

The three70-vertex graph definitions were obtained from official Sage LCF
data; their factual LCF lists, edge lists, source URL/hash, and cycles are
included. Sage software is not needed for replay. Pairwise nonisomorphism
is independently established by unequal graph-invariant counts200,215,203.

Published mathematical inputs:
 - O'Keefe-Wong1980: smallest cubic girth10 graph has70vertices.
 - Wong1983: exactly three cubic girth10 isomorphism classes at70vertices.
 - Edmonds1965: matching-polytope theorem, used for gadget turn marginals.
 - Ducoffe-Dumitru2026 Theorem5.1(3): cubic graphs through48vertices,
   used only for the previous small-component/degree13 boundary.
 - Garcia2026 and Exoo2014: gadget definitions and path spectra, independently
   enumerated from edge data by this packet's gadget checker.

Full references and the complete mathematical arguments appear in the proof
notes. No minimum-degree3-to-cubic reduction is asserted. The new computations
are not part of the prior Lean003 audit; that artifact remains separate.

COUNTERCONTROLS

The weighted K3,3 subdivision refutes the shortcut 'individual dyadic edge
lengths preserve dyadic cycles'. Its inserted vertices have degree2, so it
is not a counterexample to Erdos-Gyarfas.

The3-sheet and A8-monodromy8-sheet K4 covers refute the completeness of
checking only lifts of simple base power-of-two cycles: they possess simple
8-cycles whose base projections repeat vertices. They too are not
counterexamples to Erdos-Gyarfas.

WHAT REMAINS

Arbitrary graphs of minimum degree>=3; unrestricted nonsolvable cover
monodromy; the72-vertex cubic-bipartite boundary; and gadget families failing
the sufficient interval criteria remain outside these results. Failure of a
sufficient criterion never certifies that a power-of-two cycle is absent.
