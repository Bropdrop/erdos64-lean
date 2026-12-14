module

public import Mathlib.Combinatorics.SimpleGraph.Finite
public import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Independent statements about edge-set families in a cubic graph. -/

@[expose] public section
namespace Erdos64

def faceGaps {V : Type} [Fintype V] [DecidableEq V] (H : SimpleGraph V)
    [DecidableRel H.Adj] (S : Finset (Finset (Sym2 V))) : Finset (Sym2 V) :=
  H.edgeFinset.filter (fun e => ∀ f ∈ S, e ∉ f)

def faceExcess {V : Type} [Fintype V] [DecidableEq V] (H : SimpleGraph V)
    [DecidableRel H.Adj] (S : Finset (Finset (Sym2 V))) : ℕ :=
  ∑ e ∈ H.edgeFinset, ((S.filter (fun f => e ∈ f)).card - 2)

def uniqueTurns {V : Type} [Fintype V] [DecidableEq V] (H : SimpleGraph V)
    [DecidableRel H.Adj] (S : Finset (Finset (Sym2 V))) : Prop :=
  ∀ p ∈ S, ∀ q ∈ S, p ≠ q → ∀ w, ((p ∩ q) ∩ H.incidenceFinset w).card ≤ 1

theorem face_selection {V : Type} [Fintype V] [DecidableEq V] (H : SimpleGraph V)
    [DecidableRel H.Adj] (S : Finset (Finset (Sym2 V)))
    (regular : ∀ w, H.degree w = 3)
    (faces : ∀ p ∈ S, p ⊆ H.edgeFinset ∧ p.card ≤ 10 ∧ ∀ w,
      (p ∩ H.incidenceFinset w).card = 0 ∨ (p ∩ H.incidenceFinset w).card = 2) :
    ∃ T ⊆ S, uniqueTurns H T ∧
      (faceGaps H T).card ≤ 17 * ((faceGaps H S).card + 9 * faceExcess H S) := by
  sorry

theorem face_obstruction {V : Type} [Fintype V] [DecidableEq V] (H : SimpleGraph V)
    [DecidableRel H.Adj] (S : Finset (Finset (Sym2 V)))
    (regular : ∀ w, H.degree w = 3)
    (faces : ∀ p ∈ S, p ⊆ H.edgeFinset ∧ p.card ≤ 10 ∧ ∀ w,
      (p ∩ H.incidenceFinset w).card = 0 ∨ (p ∩ H.incidenceFinset w).card = 2)
    (estimate : ∀ T ⊆ S, uniqueTurns H T → Fintype.card V ≤ 148 * (faceGaps H T).card) :
    Fintype.card V ≤ 2516 * ((faceGaps H S).card + 9 * faceExcess H S) := by
  sorry

end Erdos64
