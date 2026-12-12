module

public import K4Lift
public import Erdos64.AffineCover

/-!
# Expanding short cycles from a selected K₄ subdivision

All algebraic conditions are on the six contracted paths. The ambient
permutations on other edges play no role.
-/

@[expose] public section

namespace Erdos64

variable {V : Type*} {B : SimpleGraph V} {L d : ℕ}

namespace UniformK4

/-- A uniform subdivision multiplies each of the three exact lengths by L. -/
theorem scale_short (U : UniformK4 B L) (C : PermutationCover B (Fin d))
    (h : ShortCycle (K4Cover.graph (U.labels C))) :
    ∃ (w : V × Fin d) (q : C.graph.Walk w w), q.IsCycle ∧
      (q.length = 4 * L ∨ q.length = 8 * L ∨ q.length = 16 * L) := by
  obtain ⟨v, p, hp, hl⟩ := h
  obtain ⟨w, q, hq, he⟩ := U.cycle_lifts C p hp
  refine ⟨w, q, hq, ?_⟩
  rw [he]
  exact hl.imp (fun h => congrArg (· * L) h)
    (Or.imp (fun h => congrArg (· * L) h) (fun h => congrArg (· * L) h))

theorem exists_scaled_cycle_of_affine (U : UniformK4 B L)
    (C : PermutationCover B (Fin d)) (F : Type*) [Field F] [Finite F]
    (ha : K4Cover.AffineMonodromy (U.labels C) F) :
    ∃ (w : V × Fin d) (q : C.graph.Walk w w), q.IsCycle ∧
      (q.length = 4 * L ∨ q.length = 8 * L ∨ q.length = 16 * L) :=
  U.scale_short C (K4Cover.exists_short_cycle_of_affine _ F ha)

theorem hasTargetCycle_of_affine (U : UniformK4 B 4)
    (C : PermutationCover B (Fin d)) (F : Type*) [Field F] [Finite F]
    (ha : K4Cover.AffineMonodromy (U.labels C) F) :
    ∃ (w : V × Fin d) (q : C.graph.Walk w w), q.IsCycle ∧
      (q.length = 16 ∨ q.length = 32 ∨ q.length = 64) :=
  U.exists_scaled_cycle_of_affine C F ha

end UniformK4

theorem base1_cover_affine (C : PermutationCover baseGraph1 (Fin d))
    (F : Type*) [Field F] [Finite F]
    (ha : K4Cover.AffineMonodromy (base1K4.labels C) F) :
    ∃ (w : Fin 24 × Fin d) (q : C.graph.Walk w w), q.IsCycle ∧
      (q.length = 16 ∨ q.length = 32 ∨ q.length = 64) :=
  base1K4.hasTargetCycle_of_affine C F ha

theorem base2_cover_affine (C : PermutationCover baseGraph2 (Fin d))
    (F : Type*) [Field F] [Finite F]
    (ha : K4Cover.AffineMonodromy (base2K4.labels C) F) :
    ∃ (w : Fin 24 × Fin d) (q : C.graph.Walk w w), q.IsCycle ∧
      (q.length = 16 ∨ q.length = 32 ∨ q.length = 64) :=
  base2K4.hasTargetCycle_of_affine C F ha

theorem base3_cover_affine (C : PermutationCover baseGraph3 (Fin d))
    (F : Type*) [Field F] [Finite F]
    (ha : K4Cover.AffineMonodromy (base3K4.labels C) F) :
    ∃ (w : Fin 24 × Fin d) (q : C.graph.Walk w w), q.IsCycle ∧
      (q.length = 16 ∨ q.length = 32 ∨ q.length = 64) :=
  base3K4.hasTargetCycle_of_affine C F ha

end Erdos64
