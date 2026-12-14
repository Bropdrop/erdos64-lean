module

public import Mathlib.Combinatorics.SimpleGraph.Finite
public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Independent specification for joint endpoint choices. -/
@[expose] public section
namespace Erdos64

def HasDyadicCycle {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ (k : ℕ) (x : V) (w : G.Walk x x), 2 ≤ k ∧ w.IsCycle ∧ w.length = 2^k

def degreeDeficit {V : Type} [Fintype V] (H : SimpleGraph V) [DecidableRel H.Adj] : ℕ :=
  ∑ v, (3 - H.degree v)

def OneDeficitBound (n : ℕ) : Prop :=
  ∀ (U : Type) [Fintype U] [Nonempty U] (H : SimpleGraph U) [DecidableRel H.Adj],
    Fintype.card U < n → degreeDeficit H ≤ 1 → HasDyadicCycle H

theorem joint_exit {V : Type} [Fintype V] (G : SimpleGraph V)
    [DecidableRel G.Adj] (degree : 3 ≤ G.minDegree) (free : ¬ HasDyadicCycle G)
    (small : OneDeficitBound (Fintype.card V)) (u v : V) (distinct : u ≠ v) :
    ∃ (i j : ℕ) (p q : G.Walk u v), 2 ≤ i ∧ 1 ≤ j ∧
      p.IsPath ∧ q.IsPath ∧ p.length = 2^i ∧ q.length = 2^j ∧
      p.snd ≠ q.snd ∧ p.penultimate ≠ q.penultimate := by
  sorry

end Erdos64
