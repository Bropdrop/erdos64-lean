module

public import K4Lift
public import Erdos64.AbelianCover

/-!
# Abelian monodromy induced by a K₄ subdivision

The hypothesis concerns only the contracted labels of the selected uniform
subdivision. The ambient cover may have arbitrary noncommuting transports.
No finite cubic bound or upper bound on the sheet number is used.
-/

@[expose] public section

namespace Erdos64

namespace UniformK4

universe u

variable {V : Type u} {B : SimpleGraph V} {L d : ℕ}

/-- A short cycle in the abelian contracted cover expands to a genuine simple
cycle of length `4 * L`, `8 * L`, or `16 * L` in the ambient cover. -/
theorem exists_scaled_cycle_of_abelian (U : UniformK4 B L)
    (C : PermutationCover B (Fin d)) (hd : 0 < d)
    (habelian : K4Cover.AbelianMonodromy (U.labels C)) :
    ∃ (w : V × Fin d) (q : C.graph.Walk w w), q.IsCycle ∧
      (q.length = 4 * L ∨ q.length = 8 * L ∨ q.length = 16 * L) := by
  obtain ⟨v, p, hp, hlength⟩ :=
    K4Cover.exists_short_cycle_of_abelian hd (U.labels C) habelian
  obtain ⟨w, q, hq, hq_length⟩ := U.cycle_lifts C p hp
  refine ⟨w, q, hq, ?_⟩
  rw [hq_length]
  rcases hlength with h4 | h8 | h16
  · exact Or.inl (congrArg (fun n => n * L) h4)
  · exact Or.inr (Or.inl (congrArg (fun n => n * L) h8))
  · exact Or.inr (Or.inr (congrArg (fun n => n * L) h16))

/-- Any common dyadic subdivision length transfers the abelian-cover
obstruction, with no finite-order hypothesis. -/
theorem hasDyadicCycle_of_abelian (U : UniformK4 B L)
    (C : PermutationCover B (Fin d)) (hd : 0 < d)
    (habelian : K4Cover.AbelianMonodromy (U.labels C))
    {r : ℕ} (hL : L = 2 ^ r) : HasDyadicCycle C.graph := by
  obtain ⟨k, v, p, hk, hp, hlength⟩ :=
    K4Cover.hasDyadicCycle_of_abelian hd (U.labels C) habelian
  obtain ⟨w, q, hq, hq_length⟩ := U.cycle_lifts C p hp
  exact ⟨k + r, w, q, by omega, hq, hq_length.trans (dyadic_mul hlength hL)⟩

/-- Length-four subdivisions yield only the three stated target lengths. -/
theorem hasTargetCycle_of_abelian (U : UniformK4 B 4)
    (C : PermutationCover B (Fin d)) (hd : 0 < d)
    (habelian : K4Cover.AbelianMonodromy (U.labels C)) :
    ∃ (w : V × Fin d) (q : C.graph.Walk w w), q.IsCycle ∧
      (q.length = 16 ∨ q.length = 32 ∨ q.length = 64) := by
  simpa using U.exists_scaled_cycle_of_abelian C hd habelian

end UniformK4

/-- Every positive-sheet cover of recorded base 1 whose selected K₄
restriction has abelian monodromy has a simple 16-, 32-, or 64-cycle. -/
theorem base1_cover_abelian {d : ℕ} (hd : 0 < d)
    (C : PermutationCover baseGraph1 (Fin d))
    (habelian : K4Cover.AbelianMonodromy (base1K4.labels C)) :
    ∃ (w : Fin 24 × Fin d) (q : C.graph.Walk w w), q.IsCycle ∧
      (q.length = 16 ∨ q.length = 32 ∨ q.length = 64) :=
  base1K4.hasTargetCycle_of_abelian C hd habelian

/-- The same unrestricted-sheet conclusion for recorded base 2. -/
theorem base2_cover_abelian {d : ℕ} (hd : 0 < d)
    (C : PermutationCover baseGraph2 (Fin d))
    (habelian : K4Cover.AbelianMonodromy (base2K4.labels C)) :
    ∃ (w : Fin 24 × Fin d) (q : C.graph.Walk w w), q.IsCycle ∧
      (q.length = 16 ∨ q.length = 32 ∨ q.length = 64) :=
  base2K4.hasTargetCycle_of_abelian C hd habelian

/-- The same unrestricted-sheet conclusion for recorded base 3. -/
theorem base3_cover_abelian {d : ℕ} (hd : 0 < d)
    (C : PermutationCover baseGraph3 (Fin d))
    (habelian : K4Cover.AbelianMonodromy (base3K4.labels C)) :
    ∃ (w : Fin 24 × Fin d) (q : C.graph.Walk w w), q.IsCycle ∧
      (q.length = 16 ∨ q.length = 32 ∨ q.length = 64) :=
  base3K4.hasTargetCycle_of_abelian C hd habelian

end Erdos64
