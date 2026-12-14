module

public import Mathlib.Combinatorics.SimpleGraph.Acyclic
public import Mathlib.Data.Nat.Dist

/-! Independent specifications for the two cycle constructions, exterior
path parities and the packing bound for short mixed intervals. -/

@[expose] public section
namespace Erdos64

theorem two_bridges {α : Type} (H : SimpleGraph α) {v w : α}
    (P : H.Walk v w) (a b c d : ℕ)
    (ab : a < b) (between : b < min c d) (distinct : c ≠ d)
    (bound : max c d ≤ P.length) (prefixPath : (P.take (max c d)).IsPath)
    (R : H.Walk (P.getVert a) (P.getVert c))
    (S : H.Walk (P.getVert b) (P.getVert d))
    (r : R.IsPath) (s : S.IsPath) (disjoint : R.support.Disjoint S.support)
    (endR : ∀ z ∈ R.support, z ∈ P.support → z = P.getVert a ∨ z = P.getVert c)
    (endS : ∀ z ∈ S.support, z ∈ P.support → z = P.getVert b ∨ z = P.getVert d) :
    ∃ C : H.Walk (P.getVert a) (P.getVert a), C.IsCycle ∧
      C.length = (b - a) + Nat.dist c d + R.length + S.length ∧
      ∀ z, z ∈ C.support ↔ z ∈ R.support ∨ z ∈ S.support ∨
        (∃ i, a ≤ i ∧ i ≤ b ∧ P.getVert i = z) ∨
        (∃ i, min c d ≤ i ∧ i ≤ max c d ∧ P.getVert i = z) := by
  sorry

theorem two_bridges_complement {α : Type} (H : SimpleGraph α) {v : α}
    (P : H.Walk v v) (isCycle : P.IsCycle) (a b c d : ℕ)
    (ab : a < b) (bc : b < c) (cd : c < d) (bound : d < P.length)
    (R : H.Walk (P.getVert a) (P.getVert c))
    (S : H.Walk (P.getVert b) (P.getVert d))
    (r : R.IsPath) (s : S.IsPath) (disjoint : R.support.Disjoint S.support)
    (endR : ∀ z ∈ R.support, z ∈ P.support → z = P.getVert a ∨ z = P.getVert c)
    (endS : ∀ z ∈ S.support, z ∈ P.support → z = P.getVert b ∨ z = P.getVert d) :
    ∃ C : H.Walk (P.getVert b) (P.getVert b), C.IsCycle ∧
      C.length = P.length - (b - a) - (d - c) + R.length + S.length ∧
      ∀ z, z ∈ C.support ↔ z ∈ R.support ∨ z ∈ S.support ∨
        (∃ i, b ≤ i ∧ i ≤ c ∧ P.getVert i = z) ∨
        z ∈ (P.drop d).support ∨ z ∈ (P.take a).support := by
  sorry

theorem contact_tree {α : Type} (H : SimpleGraph α) {v : α} (P : H.Walk v v)
    (U : Set α) (conn : (H.induce U).Connected) (off : ∀ z ∈ P.support, z ∉ U) :
    ∃ h : ℕ → ℕ, ∀ a b : ℕ, P.getVert a ≠ P.getVert b →
      (∃ u ∈ U, H.Adj (P.getVert a) u) → (∃ u ∈ U, H.Adj (P.getVert b) u) →
      ∃ R : H.Walk (P.getVert a) (P.getVert b), R.IsPath ∧ 2 ≤ R.length ∧
        R.length % 2 = (h a + h b) % 2 ∧
        ∀ z ∈ R.support, z = P.getVert a ∨ z = P.getVert b ∨ z ∈ U := by
  sorry

theorem crossing_eight {α : Type} (H : SimpleGraph α) {v : α} (P : H.Walk v v)
    (isCycle : P.IsCycle) (even : P.length % 2 = 0)
    (maximal : ∀ w : α, ∀ C : H.Walk w w, C.IsCycle → C.length % 2 = 0 → C.length ≤ P.length)
    (a b c d : ℕ) (ab : a < b) (bc : b < c) (cd : c < d) (bound : d < P.length)
    (removed : b - a + (d - c) ≤ 4)
    (R : H.Walk (P.getVert a) (P.getVert c)) (S : H.Walk (P.getVert b) (P.getVert d))
    (r : R.IsPath) (s : S.IsPath) (disjoint : R.support.Disjoint S.support)
    (endR : ∀ z ∈ R.support, z ∈ P.support → z = P.getVert a ∨ z = P.getVert c)
    (endS : ∀ z ∈ S.support, z ∈ P.support → z = P.getVert b ∨ z = P.getVert d)
    (added : 4 ≤ R.length + S.length)
    (parity : (R.length + S.length) % 2 = (b - a + (d - c)) % 2) :
    ∃ C : H.Walk (P.getVert a) (P.getVert a), C.IsCycle ∧ C.length = 8 := by
  sorry

theorem mixed_interval_bound {α : Type} (H : SimpleGraph α) {v : α} (P : H.Walk v v)
    (isCycle : P.IsCycle) (even : P.length % 2 = 0)
    (maximal : ∀ w : α, ∀ C : H.Walk w w, C.IsCycle → C.length % 2 = 0 → C.length ≤ P.length)
    (noEight : ∀ w : α, ∀ C : H.Walk w w, C.IsCycle → C.length ≠ 8)
    (n k : ℕ) (U : Fin n → Set α) (conn : ∀ c, (H.induce (U c)).Connected)
    (off : ∀ c, ∀ z ∈ P.support, z ∉ U c)
    (disjoint : ∀ c d, c ≠ d → ∀ z ∈ U c, z ∉ U d)
    (a b : Fin k → ℕ) (short : ∀ i, a i < b i ∧ b i ≤ a i + 2)
    (beforeEnd : ∀ i, b i < P.length) (apart : ∀ i j, i < j → b i < a j)
    (left right : Fin k → Fin n) (different : ∀ i, left i ≠ right i)
    (first : ∀ i, ∃ z ∈ U (left i), H.Adj (P.getVert (a i)) z)
    (second : ∀ i, ∃ z ∈ U (right i), H.Adj (P.getVert (b i)) z) :
    k ≤ 2 * (n * (n - 1)) := by
  sorry

end Erdos64
