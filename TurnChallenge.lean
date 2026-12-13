module

public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Data.Finset.Range

/-! Independent Mathlib specifications for rings of linked pentagons. -/
@[expose] public section
namespace Erdos64
open Finset

def HasDyadicCycle {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ (k : ℕ) (v : V) (p : G.Walk v v), 2 ≤ k ∧ p.IsCycle ∧ p.length = 2^k

def pentagonNear (i j : Fin 5) : Prop :=
  (i.val + 1) % 5 = j.val ∨ (j.val + 1) % 5 = i.val

theorem pentagon_turn_counts (m b f : ℕ) (size : 2 ≤ m) (count : b ≤ m)
    (triples : 3 ∣ b) (cases : f = 1 ∨ f = 2 ∧ 2 ∣ (m-b)) :
    ∃ k x y : ℕ, 2 ≤ k ∧ x ≤ m-f ∧ y ≤ f ∧ 3*m + f + 3*x + y = 2^k + b := by
  sorry

theorem pentagon_turn_cycle {V : Type} (G : SimpleGraph V) (m : ℕ) (size : 2 ≤ m)
    (label : V → ℕ) (corner : ℕ → Fin 5 → V) (a b : ℕ → Fin 5) (via : ℕ → V)
    (D F : Finset ℕ) (dr : D ⊆ range m) (fr : F ⊆ range m)
    (disjoint : ∀ i, i < m → ∀ j, label (corner i j) = i)
    (distinct : ∀ i, i < m → Function.Injective (corner i))
    (pentagons : ∀ i, i < m → ∀ j k, pentagonNear j k → G.Adj (corner i j) (corner i k))
    (contacts : ∀ i, i < m → a i ≠ b i)
    (classification : ∀ i, i < m → (pentagonNear (a i) (b i) ↔ i ∉ F))
    (edges : ∀ i ∈ D, G.Adj (corner i (b i)) (corner ((i+1)%m) (a ((i+1)%m))))
    (links : ∀ i, i < m → i ∉ D → label (via i) = i ∧ (∀ j, via i ≠ corner i j) ∧
      G.Adj (corner i (b i)) (via i) ∧ G.Adj (via i) (corner ((i+1)%m) (a ((i+1)%m))))
    (triples : 3 ∣ D.card) (cases : F.card = 1 ∨ F.card = 2 ∧ 2 ∣ (m-D.card)) :
    HasDyadicCycle G := by
  sorry

end Erdos64
