module

public import Mathlib.Combinatorics.SimpleGraph.Connectivity.Connected
public import Mathlib.SetTheory.Cardinal.Finite

/-! Independent specification of the component count and alternating choices. -/

@[expose] public section
namespace Erdos64
open SimpleGraph

variable {V : Type*}

theorem rim_component_union [Finite V] {C X Y : SimpleGraph V}
    (cx : C ≤ X) (cy : C ≤ Y) :
    Nat.card X.ConnectedComponent + Nat.card Y.ConnectedComponent ≤
      Nat.card C.ConnectedComponent + Nat.card (X ⊔ Y).ConnectedComponent := by
  sorry

theorem rim_component_double [Finite V] (G : SimpleGraph V)
    (hit : ∀ x, ∃ y, G.Adj x y) :
    2 * Nat.card G.ConnectedComponent ≤ Nat.card V := by
  sorry

def rimGraph {n : ℕ} (mate : Fin (2 * n) → Fin (2 * n)) (a : Fin 2) :
    SimpleGraph (Fin (2 * n)) :=
  SimpleGraph.fromRel (fun i j =>
    (mate i = j ∧ mate j = i) ∨
    (i.val % 2 = a.val ∧ j.val = (i.val + 1) % (2 * n)))

variable {n : ℕ} (mate : Fin (2 * n) → Fin (2 * n))

theorem rim_component_sum (pos : 0 < n) (pairs : Function.Involutive mate)
    (ne : ∀ i, mate i ≠ i) :
    Nat.card (rimGraph mate 0).ConnectedComponent +
      Nat.card (rimGraph mate 1).ConnectedComponent ≤ n + 1 := by
  sorry

theorem rim_component_choice (pos : 0 < n) (pairs : Function.Involutive mate)
    (ne : ∀ i, mate i ≠ i) :
    ∃ phase : Fin 2,
      Nat.card (rimGraph mate phase).ConnectedComponent ≤ (n + 1) / 2 ∧
      Nat.card (rimGraph mate phase).ConnectedComponent ≤ 1 + (2 * n - 2) / 4 := by
  sorry

theorem rim_small_connected (pos : 0 < n) (small : n ≤ 2)
    (pairs : Function.Involutive mate) (ne : ∀ i, mate i ≠ i) :
    ∃ phase : Fin 2, (rimGraph mate phase).Connected := by
  sorry

theorem rim_adaptive_penalty {X : Type*} (x : X) (count : X → ℕ)
    (r : ℕ → ℕ) (positive : ∀ i, 0 < r i)
    (change : ℕ → X → Fin 2 → X)
    (account : ∀ i y, ∃ f : Fin (2 * r i) → Fin (2 * r i),
      Function.Involutive f ∧ (∀ j, f j ≠ j) ∧
      ∀ a, count (change i y a) + 1 ≤ count y + Nat.card (rimGraph f a).ConnectedComponent) :
    ∃ (s : ℕ → X) (phase : ℕ → Fin 2), s 0 = x ∧
      (∀ i, s (i + 1) = change i (s i) (phase i)) ∧
      ∀ m, count (s m) ≤ count x + ∑ i ∈ Finset.range m, (2 * r i - 2) / 4 := by
  sorry

theorem rim_sum_sharp (r : ℕ) (pos : 0 < r) :
    ∃ f : Fin (2 * r) → Fin (2 * r), Function.Involutive f ∧
      (∀ j, f j ≠ j) ∧ Nat.card (rimGraph f 0).ConnectedComponent = r ∧
      Nat.card (rimGraph f 1).ConnectedComponent = 1 := by
  sorry

end Erdos64
