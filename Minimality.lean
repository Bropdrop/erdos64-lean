module

public import Main

@[expose] public section

/-!
# Unconditional compression of a hypothetical counterexample

These reductions hold at every positive sheet degree.  Their statements and
proofs require no published finite-order theorem: any dyadic cycle in a
contracted graph would expand to a dyadic simple cycle in the original cover.
Consequently a counterexample among these covers always produces a strictly
smaller nonempty simple cubic counterexample.
-/

namespace Erdos64

/-- Order minimality among nonempty finite simple cubic graphs without a
dyadic simple cycle.  The compared graph is required to have degree exactly
three at every vertex; its connectedness is not assumed. -/
def CubicOrderMinimal {V : Type} [Fintype V] (_G : SimpleGraph V) : Prop :=
  ∀ (W : Type) [Fintype W] [Nonempty W] (H : SimpleGraph W)
    [DecidableRel H.Adj],
    (∀ w, H.degree w = 3) →
    ¬ HasDyadicCycle H →
    Fintype.card V ≤ Fintype.card W

/-- Global order minimality among finite nonempty Erdős–Gyárfás
counterexamples, including every simple graph of minimum degree at least three. -/
def CounterexampleOrderMinimal {V : Type} [Fintype V] (_G : SimpleGraph V) : Prop :=
  ∀ (W : Type) [Fintype W] [Nonempty W] (H : SimpleGraph W)
    [DecidableRel H.Adj],
    3 ≤ H.minDegree →
    ¬ HasDyadicCycle H →
    Fintype.card V ≤ Fintype.card W

/-- A globally smallest counterexample is also smallest among cubic competitors. -/
theorem CounterexampleOrderMinimal.cubicOrderMinimal {V : Type} [Fintype V]
    {G : SimpleGraph V} (h : CounterexampleOrderMinimal G) : CubicOrderMinimal G := by
  intro W _ _ H _ hcubic hnone
  apply h W H ?_ hnone
  exact H.le_minDegree_of_forall_le_degree 3 (fun w => by rw [hcubic w])

namespace UniformK4

instance contractedDecidable {V : Type*} {B : SimpleGraph V} {L d : Nat}
    (U : UniformK4 B L) (C : PermutationCover B (Fin d)) :
    DecidableRel (U.contracted C).Adj := K4Cover.graphDecidable (U.labels C)

theorem no_dyadic_contracted {V : Type*} {B : SimpleGraph V} {d : Nat}
    (U : UniformK4 B 4) (C : PermutationCover B (Fin d))
    (hfree : ¬ HasDyadicCycle C.graph) : ¬ HasDyadicCycle (U.contracted C) := by
  intro h
  obtain ⟨k, v, p, hk, hp, hlength⟩ := h
  obtain ⟨w, q, hq, hqlength⟩ := U.cycle_lifts C p hp
  apply hfree
  refine ⟨k + 2, w, q, by omega, hq, ?_⟩
  simpa [hlength, Nat.pow_add] using hqlength

/-- The exact smaller graph has `4*d` vertices and is cubic at every degree. -/
theorem smaller_cubic_reduction {B : SimpleGraph (Fin 24)} {d : Nat}
    (U : UniformK4 B 4) (C : PermutationCover B (Fin d)) (hd : 1 ≤ d)
    (hfree : ¬ HasDyadicCycle C.graph) :
    (∀ v, (U.contracted C).degree v = 3) ∧
    ¬ HasDyadicCycle (U.contracted C) ∧
    Fintype.card (Fin 4 × Fin d) < Fintype.card (Fin 24 × Fin d) := by
  refine ⟨K4Cover.degree_eq_three (U.labels C), U.no_dyadic_contracted C hfree, ?_⟩
  simp only [Fintype.card_prod, Fintype.card_fin]
  omega

theorem not_cubic_order_minimal {B : SimpleGraph (Fin 24)} {d : Nat}
    (U : UniformK4 B 4) (C : PermutationCover B (Fin d)) (hd : 1 ≤ d)
    (hfree : ¬ HasDyadicCycle C.graph) : ¬ CubicOrderMinimal C.graph := by
  intro hmin
  let : Nonempty (Fin 4 × Fin d) := ⟨(0, ⟨0, by omega⟩)⟩
  obtain ⟨hcubic, hnone, hsmall⟩ := U.smaller_cubic_reduction C hd hfree
  have hlarge := hmin (Fin 4 × Fin d) (U.contracted C) hcubic hnone
  omega

end UniformK4

namespace UniformTheta

/-- A parallel pair would itself give a 16-cycle; hence a counterexample
must have three distinct matching neighbors at every sheet. -/
theorem separated_of_no_dyadic {V : Type} {B : SimpleGraph V} {d : Nat}
    (U : UniformTheta B 8) (C : PermutationCover B (Fin d))
    (hfree : ¬ HasDyadicCycle C.graph) : ThetaCover.Separated (U.labels C) := by
  by_contra hsep
  obtain ⟨v, p, hp, hlength⟩ := U.cycle_of_not_separated C hsep (by decide)
  apply hfree
  exact ⟨4, v, p, by decide, hp, hlength⟩

theorem no_dyadic_contracted {V : Type} {B : SimpleGraph V} {d : Nat}
    (U : UniformTheta B 8) (C : PermutationCover B (Fin d))
    (hfree : ¬ HasDyadicCycle C.graph) :
    ¬ HasDyadicCycle (ThetaCover.graph (U.labels C)) := by
  intro h
  obtain ⟨k, v, p, hk, hp, hlength⟩ := h
  obtain ⟨w, q, hq, hqlength⟩ := U.cycle_lifts C (CycleSequence.ofWalk p hp)
  apply hfree
  refine ⟨k + 3, w, q, by omega, hq, ?_⟩
  simpa [hlength, Nat.pow_add] using hqlength

/-- The exact smaller graph has `2*d` vertices; the parallel case has been
excluded by an unconditional, explicitly constructed simple 16-cycle. -/
theorem smaller_cubic_reduction {B : SimpleGraph (Fin 24)} {d : Nat}
    (U : UniformTheta B 8) (C : PermutationCover B (Fin d)) (hd : 1 ≤ d)
    (hfree : ¬ HasDyadicCycle C.graph) :
    ThetaCover.Separated (U.labels C) ∧
    (∀ v, (ThetaCover.graph (U.labels C)).degree v = 3) ∧
    ¬ HasDyadicCycle (ThetaCover.graph (U.labels C)) ∧
    Fintype.card (Fin 2 × Fin d) < Fintype.card (Fin 24 × Fin d) := by
  have hsep := U.separated_of_no_dyadic C hfree
  refine ⟨hsep, ThetaCover.degree_eq_three (U.labels C) hsep,
    U.no_dyadic_contracted C hfree, ?_⟩
  simp only [Fintype.card_prod, Fintype.card_fin]
  omega

theorem not_cubic_order_minimal {B : SimpleGraph (Fin 24)} {d : Nat}
    (U : UniformTheta B 8) (C : PermutationCover B (Fin d)) (hd : 1 ≤ d)
    (hfree : ¬ HasDyadicCycle C.graph) : ¬ CubicOrderMinimal C.graph := by
  intro hmin
  let : Nonempty (Fin 2 × Fin d) := ⟨(0, ⟨0, by omega⟩)⟩
  obtain ⟨_, hcubic, hnone, hsmall⟩ := U.smaller_cubic_reduction C hd hfree
  have hlarge := hmin (Fin 2 × Fin d) (ThetaCover.graph (U.labels C)) hcubic hnone
  omega

end UniformTheta

/-- At every positive degree, no dyadic-cycle-free cover of any of the four
specific census bases is an order-minimal cubic counterexample. -/
theorem census_cover_not_cubic_order_minimal {d : Nat} (hd : 1 ≤ d) (i : Fin 4)
    (C : PermutationCover (censusBase i) (Fin d)) (hfree : ¬ HasDyadicCycle C.graph) :
    ¬ CubicOrderMinimal C.graph := by
  fin_cases i
  · exact base0Theta8.not_cubic_order_minimal C hd hfree
  · exact base1K4.not_cubic_order_minimal C hd hfree
  · exact base2K4.not_cubic_order_minimal C hd hfree
  · exact base3K4.not_cubic_order_minimal C hd hfree

/-- No dyadic-cycle-free cover in these four families can be a smallest
counterexample to Erdős Problem 64, at any positive sheet degree. -/
theorem census_cover_not_counterexample_order_minimal {d : Nat} (hd : 1 ≤ d) (i : Fin 4)
    (C : PermutationCover (censusBase i) (Fin d)) (hfree : ¬ HasDyadicCycle C.graph) :
    ¬ CounterexampleOrderMinimal C.graph := by
  intro hmin
  exact census_cover_not_cubic_order_minimal hd i C hfree hmin.cubicOrderMinimal

end Erdos64
