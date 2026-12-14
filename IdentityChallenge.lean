module

public import Mathlib.Combinatorics.SimpleGraph.Finite
public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Algebra.BigOperators.Group.List.Basic

/-! Independent specification for the terminal path identity. The
linear order is part of the input. All four paths and the edge are
chosen before the target monoid or the edge weights. -/

@[expose] public section
namespace Erdos64

theorem terminal_identity {V : Type} [LinearOrder V] [Fintype V]
    (J : SimpleGraph V) [DecidableRel J.Adj] (x y : V)
    (vertices : 3 ≤ Fintype.card V) (lo : ∀ z, x ≤ z) (hi : ∀ z, z ≤ y)
    (before : ∀ z, x < z → z < y → ∃ a, a < z ∧ J.Adj a z)
    (after : ∀ z, x < z → z < y → ∃ b, z < b ∧ J.Adj z b)
    (degree : ∀ z, x < z → z < y → 3 ≤ J.degree z) :
    ∃ (a b : V) (p q r s : J.Walk x y),
      a < b ∧ J.Adj a b ∧ p.IsPath ∧ q.IsPath ∧ r.IsPath ∧ s.IsPath ∧
      p.length + s.length = q.length + r.length + 2 ∧
      ∀ (W : Type) [AddCommMonoid W] (weight : Sym2 V → W),
        (p.edges.map weight).sum + (s.edges.map weight).sum =
          (q.edges.map weight).sum + (r.edges.map weight).sum +
            weight (Sym2.mk a b) + weight (Sym2.mk a b) := by
  sorry

end Erdos64
