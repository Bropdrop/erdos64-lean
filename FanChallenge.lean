module

public import Mathlib.Combinatorics.SimpleGraph.Paths

/-! Independent specification of forced overlapping segments on a girth cycle. -/
@[expose] public section

namespace Erdos64

theorem forced_overlap {V : Type} (G : SimpleGraph V) (P s : ℕ)
    (positive : 0 < s) (short : s < P)
    (girth : ∀ (x : V) (d : G.Walk x x), d.IsCycle → P + s ≤ d.length)
    (absent : ∀ (x : V) (d : G.Walk x x), d.IsCycle → d.length ≠ 2 * P)
    (x : V) (d : G.Walk x x) (cycle : d.IsCycle) (size : d.length = P + s) :
    ∃ c : G.Walk x x, (c = d ∨ c = d.reverse) ∧
      ∃ i : ℕ, i < P ∧
        (∀ p : G.Walk (c.getVert (i+s)) (c.getVert i),
          p.IsPath → p.length = P → p.snd = c.getVert (i+s+1)) ∧
        (∀ p : G.Walk (c.getVert (i+1+s)) (c.getVert (i+1)),
          p.IsPath → p.length = P → p.penultimate = c.getVert i) := by
  sorry

end Erdos64
