# Internal review and evidence record

15 December 2026. This is an internal research review. No new Lean
formalization, external peer review, or unrestricted solution is claimed.

## Review organization

Three parallel investigations covered contraction compatibility, pentagon
corridor packing and controls, and the preceding density proof. The root
investigation proved the small-quotient exclusion, checked the algebra,
read the new core verifiers, and reconciled the sources. The contraction
proof and the small-quotient arguments received separate internal review.
All findings below refer to the exact files hashed in the manifest.

| Item | Review outcome and limits |
| --- | --- |
| Exact cycle/subset criterion | Accepted for the compressed cyclic walk of a fixed original cycle. A twice-visited contracted block prevents that walk from being simple; finding some cycle in its image edge set is a different claim. |
| Two consecutive scales | Accepted using the exact mixed-turn sumset classification. Low-end holes and the all-D upper hole are handled explicitly. Different original cycles need not use the same two scales. |
| Two-Sperner and integrated bounds | Accepted. Positive internal path lengths make image lengths strictly decrease on a subset chain. The ceil(t/2) corollary requires every participating cycle to meet all t blocks. |
| Actual contraction controls | Independently enumerated original and quotient cycle sets agree with the compatibility formula. Degree deficits 8, 31, and 14 prevent confusing the controls with counterexamples to the conjecture. |
| Two-pentagon corridors | Accepted. A matching in the obstructed-pentagon graph makes internal vertices and used ports distinct. The 11/29 coefficient is restricted to the spanning all-obstructed-three-contact case. |
| Saturated balance control | Accepted as a control for the sufficient criterion under C3/C4/C8 exclusions. The graph has a verified C16 and zero theta blocks; it does not satisfy the all-scale or global-minimality assumptions. |
| Small cluster quotients | Accepted as a written restricted theorem. The prescribed-pair square lemma and the order-eight square lemma prove the exclusion analytically; enumeration is corroboration. Global minimality is among all minimum-degree-three graphs. |
| PR #44 exceptional circuits and corridors | Accepted after review of actual host routing. The boundary identity requires induced blocks and counts all actual inter-block edges, and an effective pentagon corridor has at least one pentagon. See the detailed review. |
| Floor remainder and subcubic deficit | Algebra checked separately against exact port and edge counts, including empty theta families and isolated outside vertices. No improvement of the matching coefficient is claimed. |

## Source lineage

- PR #42, `c5c210f7c86ba3adb361657514d30c31d016a30c`:
  theta density and exact mixed pentagon/theta lifting.
- PR #43, `3bc143d8a6949a85d3e84adeab33cd21517aea89`:
  exact mixed-turn spectra, balance criterion, and global-minimality
  pentagon degeneracy. Its pinned verifier was replayed by the root
  investigation and is copied unchanged in `parents/`.
- PR #44, `141c228e8e88a4e2d41860633adc46faa9d54417`:
  vertex-disjoint exceptional C circuits, compatible corridors, and the
  3/8 eligible-edge coefficient. Its pinned verifier was replayed by the
  independent audit investigation and is copied unchanged in `audit/`.
- PR #45, `708d818c6a693c7ad7ed2598b72134890b193f1d`:
  partial-theta contraction. This is the immediate parent. The mathematical
  contraction input was reviewed; its 878,695-profile sweep was not rerun
  in this continuation.
- Separate source `ab43ecf3a9151c041ba03f66c9d13f6bee846841`:
  five-port residual refinement used in the small-quotient argument. Its
  files remain on their original research branch.

The density/corridor line retains the dependency on Yeo's properly colored
cycle separator theorem. The mixed-turn line retains its finite induction
certificate. These inputs are explicitly identified rather than being
relabeled as newly formalized or assumption-free results.

## Verification executed

The root investigation executed the theta-subset, bad-three/balance,
small-quotient, and pinned PR #43 programs. The independent audit
investigation executed the PR #44 source program and the new actual-host
splice program. All six completed successfully. The copied source hashes
were compared with the pinned repository versions. The new manifest hashes
the scripts, proofs, and saved receipts together.

Detailed review files:

- [Two-scale proof and control review](audit/TWO_SCALE_REVIEW.md).
- [PR #44 source and routing review](audit/PR44_REVIEW.md).
- [Exact remainder and deficit derivation](audit/THETA_CORRIDOR_DEFICIT_EXTENSION.md).

## What this review does not establish

The constraints on individual cycle rows have not been converted into a
contradiction for their combined coverage. There is no universal reduction
to a spanning pentagon/theta partition, and no treatment that closes all
primitive cores or mixed degrees. The restricted 56-vertex bound is not
presented as a historical priority claim. The unrestricted conjecture
remains unresolved.
