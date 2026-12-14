module

public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Data.Nat.Dist

/-! Independent specification for arbitrary lengths of connecting paths,
including equal or reversed contact positions on the second path. -/

@[expose] public section
namespace Erdos64

theorem bridge_returns {α : Type} (H : SimpleGraph α) {a₁ a₂ b₁ b₂ : α}
    (P : H.Walk a₁ a₂) (Q : H.Walk b₁ b₂) (disjoint : P.support.Disjoint Q.support)
    (m : ℕ) (x y : Fin m → ℕ)
    (R : ∀ t, H.Walk (P.getVert (x t)) (Q.getVert (y t)))
    (paths : ∀ t, (R t).IsPath)
    (meetsP : ∀ t w, w ∈ (R t).support → w ∈ P.support → w = P.getVert (x t))
    (meetsQ : ∀ t w, w ∈ (R t).support → w ∈ Q.support → w = Q.getVert (y t))
    (overlap : ∀ s t, s ≠ t → ∀ w ∈ (R s).support, w ∈ (R t).support → w ∈ Q.support)
    (pathQ : Q.IsPath) (boundQ : ∀ t, y t ≤ Q.length)
    (s t : Fin m) (distinct : s ≠ t) :
    ∃ T : H.Walk (P.getVert (x s)) (P.getVert (x t)),
      T.IsPath ∧ T.length = (R s).length + Nat.dist (y s) (y t) + (R t).length ∧
      (∀ w ∈ T.support, w ∈ P.support → w = P.getVert (x s) ∨ w = P.getVert (x t)) ∧
      ∀ w ∈ T.support, w ∈ (R s).support ∨ w ∈ Q.support ∨ w ∈ (R t).support := by
  sorry

theorem bridge_cycles {α : Type} (H : SimpleGraph α) {a₁ a₂ b₁ b₂ : α}
    (P : H.Walk a₁ a₂) (Q : H.Walk b₁ b₂) (disjoint : P.support.Disjoint Q.support)
    (m : ℕ) (x y : Fin m → ℕ)
    (R : ∀ t, H.Walk (P.getVert (x t)) (Q.getVert (y t)))
    (paths : ∀ t, (R t).IsPath)
    (meetsP : ∀ t w, w ∈ (R t).support → w ∈ P.support → w = P.getVert (x t))
    (meetsQ : ∀ t w, w ∈ (R t).support → w ∈ Q.support → w = Q.getVert (y t))
    (overlap : ∀ s t, s ≠ t → ∀ w ∈ (R s).support, w ∈ (R t).support → w ∈ Q.support)
    (pathQ : Q.IsPath) (boundQ : ∀ t, y t ≤ Q.length)
    (pathP : P.IsPath) (boundP : ∀ t, x t ≤ P.length) (sorted : StrictMono x)
    (s t : Fin m) (before : s < t) :
    ∃ C : H.Walk (P.getVert (x s)) (P.getVert (x s)), C.IsCycle ∧
      C.length = (x t - x s) + Nat.dist (y s) (y t) + (R s).length + (R t).length ∧
      ∀ w ∈ C.support, w ∈ P.support ∨ w ∈ Q.support ∨
        w ∈ (R s).support ∨ w ∈ (R t).support := by
  sorry

theorem bridge_cycle_identity {α : Type} (H : SimpleGraph α) {a₁ a₂ b₁ b₂ : α}
    (P : H.Walk a₁ a₂) (Q : H.Walk b₁ b₂) (disjoint : P.support.Disjoint Q.support)
    (m : ℕ) (x y : Fin m → ℕ)
    (R : ∀ t, H.Walk (P.getVert (x t)) (Q.getVert (y t)))
    (paths : ∀ t, (R t).IsPath)
    (meetsP : ∀ t w, w ∈ (R t).support → w ∈ P.support → w = P.getVert (x t))
    (meetsQ : ∀ t w, w ∈ (R t).support → w ∈ Q.support → w = Q.getVert (y t))
    (overlap : ∀ s t, s ≠ t → ∀ w ∈ (R s).support, w ∈ (R t).support → w ∈ Q.support)
    (pathQ : Q.IsPath) (boundQ : ∀ t, y t ≤ Q.length)
    (pathP : P.IsPath) (boundP : ∀ t, x t ≤ P.length) (sorted : StrictMono x)
    (s t u : Fin m) (st : s < t) (tu : t < u) :
    ∃ C : H.Walk (P.getVert (x s)) (P.getVert (x s)),
    ∃ D : H.Walk (P.getVert (x t)) (P.getVert (x t)),
    ∃ E : H.Walk (P.getVert (x s)) (P.getVert (x s)),
      C.IsCycle ∧ D.IsCycle ∧ E.IsCycle ∧
      C.length = (x t - x s) + Nat.dist (y s) (y t) + (R s).length + (R t).length ∧
      D.length = (x u - x t) + Nat.dist (y t) (y u) + (R t).length + (R u).length ∧
      E.length = (x u - x s) + Nat.dist (y s) (y u) + (R s).length + (R u).length ∧
      C.length + D.length = E.length +
        2 * ((R t).length + (min (y s) (y u) - y t) + (y t - max (y s) (y u))) := by
  sorry

end Erdos64
