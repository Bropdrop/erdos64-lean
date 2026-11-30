module

public import K4Lift
public import ThetaParallel
public import Rule30Bridge

@[expose] public section

/-!+# Four census bases: arbitrary covers on at most twelve sheets

All finite subdivision certificates and all covering/expansion arguments are
proved in this package. The published cubic order-48 theorem is a visible
parameter `bound : CubicBound48`, not an axiom and not a placeholder proof.
The output uses Mathlib's actual `SimpleGraph.Walk.IsCycle` definition.
-/

namespace Erdos64

/-- The exact power-of-two cycle lengths furnished by this reduction. -/
def HasTargetCycle {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧
    (p.length = 16 ∨ p.length = 32 ∨ p.length = 64 ∨ p.length = 128)

namespace UniformTheta

/-- The theta case splits into parallel paths (an unconditional length-16
cycle) and a simple cubic contracted graph (the explicit external bound). -/
theorem hasTargetCycle_of_small (bound : CubicBound48)
    {V : Type} {B : SimpleGraph V} (U : UniformTheta B 8)
    {d : Nat} (C : PermutationCover B (Fin d))
    (hd : 1 ≤ d) (hd12 : d ≤ 12) : HasTargetCycle C.graph := by
  classical
  by_cases hsep : ThetaCover.Separated (U.labels C)
  · obtain ⟨k, hk, hcard, ⟨Q⟩⟩ := ThetaCover.boundedCycleSequence_of_small
      bound hd (by omega) (U.labels C) hsep
    have hsmall : 2 ^ k ≤ 24 := by omega
    have hkmax : k ≤ 4 := by
      by_contra hlarge
      have hk5 : 5 ≤ k := by omega
      have hpow := Nat.pow_le_pow_right (n := 2) (by decide) hk5
      norm_num at hpow
      omega
    obtain ⟨v, p, hp, hlen⟩ := U.cycle_lifts C Q
    refine ⟨v, p, hp, ?_⟩
    interval_cases k <;> norm_num at hlen ⊢ <;> omega
  · obtain ⟨v, p, hp, hlen⟩ := U.cycle_of_not_separated C hsep (by decide)
    exact ⟨v, p, hp, Or.inl hlen⟩

end UniformTheta

/-- The four specific public-census graphs; no statement about other bases
is hidden in the finite index. -/
def censusBase (i : Fin 4) : SimpleGraph (Fin 24) :=
  match i.val with
  | 0 => baseGraph0
  | 1 => baseGraph1
  | 2 => baseGraph2
  | _ => baseGraph3

theorem base0_cover_target (bound : CubicBound48) {d : Nat}
    (hd : 1 ≤ d) (hd12 : d ≤ 12)
    (C : PermutationCover baseGraph0 (Fin d)) : HasTargetCycle C.graph :=
  base0Theta8.hasTargetCycle_of_small bound C hd hd12

theorem base1_cover_target (bound : CubicBound48) {d : Nat}
    (hd : 1 ≤ d) (hd12 : d ≤ 12)
    (C : PermutationCover baseGraph1 (Fin d)) : HasTargetCycle C.graph :=
  base1K4.hasTargetCycle_of_small bound C hd hd12

theorem base2_cover_target (bound : CubicBound48) {d : Nat}
    (hd : 1 ≤ d) (hd12 : d ≤ 12)
    (C : PermutationCover baseGraph2 (Fin d)) : HasTargetCycle C.graph :=
  base2K4.hasTargetCycle_of_small bound C hd hd12

theorem base3_cover_target (bound : CubicBound48) {d : Nat}
    (hd : 1 ≤ d) (hd12 : d ≤ 12)
    (C : PermutationCover baseGraph3 (Fin d)) : HasTargetCycle C.graph :=
  base3K4.hasTargetCycle_of_small bound C hd hd12

/-- Main restricted theorem. No condition on commutation, transitivity,
connectedness, or the monodromy group is imposed on the edge permutations. -/
theorem up_to_twelve_sheet_census_covers (bound : CubicBound48) {d : Nat}
    (hd : 1 ≤ d) (hd12 : d ≤ 12) (i : Fin 4)
    (C : PermutationCover (censusBase i) (Fin d)) : HasTargetCycle C.graph := by
  fin_cases i
  · exact base0_cover_target bound hd hd12 C
  · exact base1_cover_target bound hd hd12 C
  · exact base2_cover_target bound hd hd12 C
  · exact base3_cover_target bound hd hd12 C

/-- The requested eight-sheet result, specialized from the stronger theorem. -/
theorem eight_sheet_census_covers (bound : CubicBound48) (i : Fin 4)
    (C : PermutationCover (censusBase i) (Fin 8)) : HasTargetCycle C.graph :=
  up_to_twelve_sheet_census_covers bound (by decide) (by decide) i C

/-- The target lengths are indeed powers of two in the standard cycle predicate. -/
theorem HasTargetCycle.hasDyadicCycle {V : Type*} {G : SimpleGraph V}
    (h : HasTargetCycle G) : HasDyadicCycle G := by
  obtain ⟨v, p, hp, hlen⟩ := h
  rcases hlen with h16 | h32 | h64 | h128
  · exact ⟨4, v, p, by decide, hp, h16⟩
  · exact ⟨5, v, p, by decide, hp, h32⟩
  · exact ⟨6, v, p, by decide, hp, h64⟩
  · exact ⟨7, v, p, by decide, hp, h128⟩

end Erdos64
