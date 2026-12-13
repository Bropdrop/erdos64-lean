module

public import Mathlib.Combinatorics.SimpleGraph.Finite
public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Independent Mathlib-only specification for paths between contacts. -/
@[expose] public section
namespace Erdos64
open Finset

def HasDyadicCycle {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ (k : ℕ) (x : V) (w : G.Walk x x), 2 ≤ k ∧ w.IsCycle ∧ w.length = 2^k

def degreeDeficit {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] : ℕ :=
  ∑ v, (3 - G.degree v)

def OneDeficitBound (n : ℕ) : Prop :=
  ∀ (U : Type) [Fintype U] [Nonempty U] (H : SimpleGraph U) [DecidableRel H.Adj],
    Fintype.card U < n → degreeDeficit H ≤ 1 → HasDyadicCycle H

theorem collapse_contacts {α : Type} [Fintype α] [DecidableEq α]
    (H : SimpleGraph α) [DecidableRel H.Adj] (inside contacts : Finset α)
    (free : ¬ HasDyadicCycle H) (minimal : OneDeficitBound (Fintype.card α))
    (separate : Disjoint inside contacts) (room : inside.card + 2 ≤ Fintype.card α)
    (incidences : 3 ≤ ∑ v : inside, (contacts.filter fun w => H.Adj v.val w).card)
    (shortfall : (∑ v : inside, (3 - ((H.induce (↑inside : Set α)).degree v +
      (contacts.filter fun w => H.Adj v.val w).card))) ≤ 1) :
    ∃ (j : ℕ) (x y : α) (R : H.Walk x y), 1 ≤ j ∧ x ∈ contacts ∧ y ∈ contacts ∧
      x ≠ y ∧ R.IsPath ∧ R.length = 2^j ∧
      ∀ w ∈ R.support, w = x ∨ w = y ∨ w ∈ inside := by
  sorry

end Erdos64
