module

public import Mathlib.Combinatorics.SimpleGraph.Finite
public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Independent Mathlib-only statements for the pentagon theorems. -/
@[expose] public section
namespace Erdos64

def HasDyadicCycle {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ (k : ℕ) (v : V) (p : G.Walk v v), 2 ≤ k ∧ p.IsCycle ∧ p.length = 2^k

def degreeDeficit {V : Type} [Fintype V] (H : SimpleGraph V) [DecidableRel H.Adj] : ℕ :=
  ∑ v, (3 - H.degree v)

def pentagonNear (i j : Fin 5) : Prop :=
  (i.val + 1) % 5 = j.val ∨ (j.val + 1) % 5 = i.val

structure PentagonSystem {V W : Type} (G : SimpleGraph V) (π : V → W) where
  node : W → Fin 5 → V
  loc : ∀ w i, π (node w i) = w
  inj : ∀ w, Function.Injective (node w)
  sides : ∀ w i j, pentagonNear i j → G.Adj (node w i) (node w j)

variable {V W : Type} {G : SimpleGraph V} {π : V → W}

theorem PentagonSystem.linked [Fintype W] (D : PentagonSystem G π) (root : W)
    (first : ∃ z i j, root ≠ z ∧ G.Adj (D.node root i) (D.node z j))
    (links : ∀ w, w ≠ root → ∀ i, ∃ z j, w ≠ z ∧ G.Adj (D.node w i) (D.node z j)) :
    HasDyadicCycle G := by
  sorry

theorem pentagon_cover [Fintype V] [Fintype W] [Nonempty V] [DecidableRel G.Adj]
    (D : PentagonSystem G π) (spanning : ∀ v, ∃ i, D.node (π v) i = v)
    (deficit : degreeDeficit G ≤ 1) : HasDyadicCycle G := by
  sorry

theorem pentagon_terminal_path [Fintype V] [Fintype W] [Nonempty V] [DecidableRel G.Adj]
    (D : PentagonSystem G π) (spanning : ∀ v, ∃ i, D.node (π v) i = v)
    (deficit : degreeDeficit G ≤ 1) (r : V)
    (avoid : ¬HasDyadicCycle (G.induce {x | x ≠ r})) :
    ∃ (k : ℕ) (a b : {x : V // x ≠ r}) (q : (G.induce {x | x ≠ r}).Walk a b),
      2 ≤ k ∧ G.Adj r a.val ∧ G.Adj r b.val ∧ a ≠ b ∧ q.IsPath ∧ q.length + 2 = 2^k := by
  sorry

end Erdos64
