module

public import Mathlib.Combinatorics.SimpleGraph.Finite
public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Independent Mathlib-only statement of the incidence test. -/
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

variable {V X Y : Type} [Fintype V] [Fintype X] [Fintype Y]
  [Nonempty X] [Nonempty Y] [DecidableEq X]

theorem parity_selection (R : Y → Finset X)
    (col : ∀ x, ((univ : Finset Y).filter (fun y => x ∈ R y)).card = 3)
    (size : Fintype.card Y ≤ Fintype.card X + 1) :
    ∃ S : Finset X, S.Nonempty ∧ ∃ z : Y, ∀ y : Y, y ≠ z → (R y ∩ S).card % 2 = 0 := by
  sorry

theorem parity_reduction (G : SimpleGraph V) (a : X → V) (b : Y → V)
    (ha : Function.Injective a) (hb : Function.Injective b) (sep : ∀ x y, a x ≠ b y)
    (R : Y → Finset X) (edges : ∀ y x, x ∈ R y → G.Adj (a x) (b y))
    (col : ∀ x, ((univ : Finset Y).filter (fun y => x ∈ R y)).card = 3)
    (cap : ∀ y, (R y).card ≤ 3) (size : Fintype.card Y ≤ Fintype.card X + 1)
    (small : OneDeficitBound (Fintype.card V)) : HasDyadicCycle G := by
  sorry

theorem parity_terminal_path (G : SimpleGraph V) (a : X → V) (b : Y → V)
    (ha : Function.Injective a) (hb : Function.Injective b) (sep : ∀ x y, a x ≠ b y)
    (R : Y → Finset X) (edges : ∀ y x, x ∈ R y → G.Adj (a x) (b y))
    (col : ∀ x, ((univ : Finset Y).filter (fun y => x ∈ R y)).card = 3)
    (cap : ∀ y, (R y).card ≤ 3) (size : Fintype.card Y ≤ Fintype.card X + 1)
    (small : OneDeficitBound (Fintype.card V))
    (r : V) (free : ¬ HasDyadicCycle (G.induce {v | v ≠ r})) :
    ∃ (k : ℕ) (x y : {v : V // v ≠ r}) (p : (G.induce {v | v ≠ r}).Walk x y),
      2 ≤ k ∧ G.Adj r x.val ∧ G.Adj r y.val ∧ x ≠ y ∧ p.IsPath ∧ p.length + 2 = 2^k := by
  sorry

end Erdos64
