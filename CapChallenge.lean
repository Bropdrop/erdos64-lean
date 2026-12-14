module

public import Mathlib.Combinatorics.SimpleGraph.Paths

/-! Independent specification for choosing the two closing positions. -/
@[expose] public section
namespace Erdos64

def HasDyadicCycle {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ (k : ℕ) (x : V) (w : G.Walk x x), 2 ≤ k ∧ w.IsCycle ∧ w.length = 2^k

theorem cap_placement (z r : ℕ → ℕ) (m B k : ℕ)
    (zero : z 0 = 0)
    (cost : ∀ i, i < m → z i + 1 ≤ z (i + 1) ∧ z (i + 1) ≤ z i + B)
    (caps : ∀ i, i ≤ m → 1 ≤ r i ∧ r i ≤ B)
    (big : 64 * B ^ 2 ≤ 2 ^ k) (many : 2 * 2 ^ k ≤ m) :
    ∃ i j t : ℕ, i < j ∧ j ≤ m ∧ t ≤ j - i ∧
      (z j - z i + r i + r j + 2 * t = 2 ^ k ∨
       z j - z i + r i + r j + 2 * t = 2 ^ (k + 1)) := by
  sorry

theorem cap_dyadic {V : Type} (G : SimpleGraph V) (z r : ℕ → ℕ) (m B k : ℕ)
    (zero : z 0 = 0)
    (cost : ∀ i, i < m → z i + 1 ≤ z (i + 1) ∧ z (i + 1) ≤ z i + B)
    (caps : ∀ i, i ≤ m → 1 ≤ r i ∧ r i ≤ B)
    (big : 64 * B ^ 2 ≤ 2 ^ k) (many : 2 * 2 ^ k ≤ m)
    (cycles : ∀ i j t : ℕ, i < j → j ≤ m → t ≤ j - i →
      ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧
        p.length = z j - z i + r i + r j + 2 * t) :
    HasDyadicCycle G := by
  sorry

end Erdos64
