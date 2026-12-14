module

public import Mathlib.Combinatorics.SimpleGraph.Finite
public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Independent contact replacement specifications in the exterior graph. -/
@[expose] public section
namespace Erdos64

def HasDyadicCycle {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ (k : ℕ) (x : V) (w : G.Walk x x), 2 ≤ k ∧ w.IsCycle ∧ w.length = 2^k

def degreeDeficit {V : Type} [Fintype V] (H : SimpleGraph V) [DecidableRel H.Adj] : ℕ :=
  ∑ v, (3 - H.degree v)

def OneDeficitBound (n : ℕ) : Prop :=
  ∀ (U : Type) [Fintype U] [Nonempty U] (H : SimpleGraph U) [DecidableRel H.Adj],
    Fintype.card U < n → degreeDeficit H ≤ 1 → HasDyadicCycle H

theorem contact_star_path {V : Type} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) [DecidableRel G.Adj] (S : Finset V)
    (free : ¬ HasDyadicCycle G) (small : OneDeficitBound (Fintype.card V + 2))
    (budget : (∑ v, (3 - (G.degree v + if v ∈ S then 1 else 0))) + (3 - S.card) ≤ 1) :
    ∃ (k : ℕ) (u v : V) (w : G.Walk u v), 2 ≤ k ∧ u ∈ S ∧ v ∈ S ∧
      u ≠ v ∧ w.IsPath ∧ w.length + 2 = 2 ^ k := by
  sorry

theorem contact_split_paths {V : Type} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) [DecidableRel G.Adj] (S T : Finset V) (join : Bool)
    (free : ¬ HasDyadicCycle G) (small : OneDeficitBound (Fintype.card V + 3))
    (budget : (∑ v, (3 - (G.degree v + (if v ∈ S then 1 else 0) +
          (if v ∈ T then 1 else 0)))) +
      (3 - (S.card + if join then 1 else 0)) + (3 - (T.card + if join then 1 else 0)) ≤ 1) :
    (∃ (k : ℕ) (u v : V) (w : G.Walk u v), 2 ≤ k ∧
      ((u ∈ S ∧ v ∈ S) ∨ (u ∈ T ∧ v ∈ T)) ∧ u ≠ v ∧ w.IsPath ∧ w.length + 2 = 2^k) ∨
    (join = true ∧ ∃ (k : ℕ) (u v : V) (w : G.Walk u v), 2 ≤ k ∧
      u ∈ S ∧ v ∈ T ∧ w.IsPath ∧ w.length + 3 = 2^k) ∨
    (∃ (k : ℕ) (u v s t : V) (p : G.Walk u s) (q : G.Walk v t), 2 ≤ k ∧
      u ∈ S ∧ v ∈ S ∧ s ∈ T ∧ t ∈ T ∧ p.IsPath ∧ q.IsPath ∧ p.support.Disjoint q.support ∧
      p.length + q.length + 4 = 2^k) := by
  sorry

theorem triangle_contact_pair {V : Type} [Fintype V] (G : SimpleGraph V)
    [DecidableRel G.Adj] (a b c : V) (ab : a ≠ b) (ac : a ≠ c) (bc : b ≠ c)
    (free : ¬ HasDyadicCycle G) (small : OneDeficitBound (Fintype.card V + 3))
    (lower : ∀ v, 2 ≤ G.degree v)
    (other : ∀ v, v ≠ a → v ≠ b → v ≠ c → 3 ≤ G.degree v)
    (exclude : ∀ u, u = a ∨ u = b → ∀ (k : ℕ) (w : G.Walk u c),
      2 ≤ k → w.IsPath → w.length + 3 ≠ 2 ^ k) :
    ∃ (k : ℕ) (w : G.Walk a b), 2 ≤ k ∧ w.IsPath ∧ w.length + 2 = 2 ^ k := by
  sorry

theorem triangle_contact_at {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V)
    [DecidableRel G.Adj] (a b c : V) (ab : a ≠ b) (ac : a ≠ c) (bc : b ≠ c)
    (free : ¬ HasDyadicCycle G) (small : OneDeficitBound (Fintype.card V + 3))
    (budget : (∑ v : V, (3 - (G.degree v + (if v ∈ ({a,b} : Finset V) then 1 else 0) +
      (if v ∈ ({a,c} : Finset V) then 1 else 0)))) ≤ 1)
    (short : ∀ (u v : V), (u = a ∨ u = b) → (v = a ∨ v = c) → u ≠ v →
      ∀ (k : ℕ) (w : G.Walk u v), 2 ≤ k → w.IsPath → w.length + 3 ≠ 2^k)
    (long : ∀ (k : ℕ) (w : G.Walk b c), 2 ≤ k → w.IsPath → w.length + 4 ≠ 2^k) :
    ∃ (k : ℕ) (t : V) (w : G.Walk a t),
      2 ≤ k ∧ (t = b ∨ t = c) ∧ w.IsPath ∧ w.length + 2 = 2^k := by
  sorry

end Erdos64
