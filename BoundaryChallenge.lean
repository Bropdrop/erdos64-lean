module

public import Mathlib.Combinatorics.SimpleGraph.Finite
public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Independent Mathlib-only specification for boundary graphs represented by paths. -/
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

theorem boundary_lift {A B : Type} (Q : SimpleGraph A) (H : SimpleGraph B)
    (port : A → B) (distinct : Function.Injective port) (j : ℕ)
    (route : ∀ u v : A, Q.Adj u v → H.Walk (port u) (port v))
    (correct : ∀ u v (h : Q.Adj u v), (route u v h).IsPath ∧ (route u v h).length = 2 ^ j)
    (outside : ∀ u v (h : Q.Adj u v) i, 0 < i → i < 2 ^ j →
      ∀ a, (route u v h).getVert i ≠ port a)
    (apart : ∀ u v x y (h : Q.Adj u v) (k : Q.Adj x y), s(u,v) ≠ s(x,y) →
      ∀ i l, 0 < i → i < 2 ^ j → 0 < l → l < 2 ^ j →
        (route u v h).getVert i ≠ (route x y k).getVert l)
    (avoid : ¬ HasDyadicCycle H) : ¬ HasDyadicCycle Q := by
  sorry

theorem boundary_deficit {A : Type} [Fintype A] [Nonempty A] (Q : SimpleGraph A)
    [DecidableRel Q.Adj] (bound : ℕ) (minimal : OneDeficitBound bound)
    (smaller : Fintype.card A < bound) (avoid : ¬ HasDyadicCycle Q) :
    2 ≤ degreeDeficit Q := by
  sorry

theorem boundary_edges {A : Type} [Fintype A] (Q : SimpleGraph A)
    [DecidableRel Q.Adj] (bound : ℕ) (minimal : OneDeficitBound bound)
    (smaller : Fintype.card A < bound) (avoid : ¬ HasDyadicCycle Q) :
    Q.edgeFinset.card ≤ 2 * Fintype.card A - 3 := by
  sorry

end Erdos64
