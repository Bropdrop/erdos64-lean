module

public import Mathlib.Combinatorics.SimpleGraph.Clique
public import Mathlib.Combinatorics.SimpleGraph.Paths

/-! Independent specification for choosing and realizing three
nonconflicting detours. Index j denotes the edge from v j to
v ((j + 1) % n). -/

@[expose] public section
namespace Erdos64

variable {I : Type}

theorem independent_marks [Fintype I] (conflict : SimpleGraph I)
    (nine : 9 ≤ Fintype.card I) (noFour : conflict.CliqueFree 4) :
    ∃ U : Finset I, conflictᶜ.IsNClique 3 U := by
  sorry

theorem three_mark_detours {V : Type} [Fintype I]
    (G : SimpleGraph V) (conflict : SimpleGraph I) (n extra : ℕ)
    (v : ℕ → V) (size : 3 ≤ n)
    (distinct : ∀ j k, j < n → k < n → v j = v k → j = k)
    (adjacent : ∀ j < n, G.Adj (v j) (v ((j+1)%n)))
    (nine : 9 ≤ Fintype.card I) (noFour : conflict.CliqueFree 4)
    (position : I → ℕ) (unique : Function.Injective position)
    (bounded : ∀ a, position a < n)
    (route : ∀ a, G.Walk (v (position a)) (v ((position a+1)%n)))
    (path : ∀ a, (route a).IsPath)
    (len : ∀ a, (route a).length = extra + 1)
    (fresh : ∀ a j, 0 < j → j < extra + 1 → ∀ k < n, (route a).getVert j ≠ v k)
    (disjoint : ∀ a b, a ≠ b → ¬ conflict.Adj a b →
      ∀ j k, 0 < j → j < extra + 1 → 0 < k → k < extra + 1 →
        (route a).getVert j ≠ (route b).getVert k) :
    ∃ (start : V) (cycle : G.Walk start start), cycle.IsCycle ∧ cycle.length = n + 3 * extra := by
  sorry

end Erdos64
