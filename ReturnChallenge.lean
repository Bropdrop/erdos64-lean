module

public import Mathlib.Combinatorics.SimpleGraph.Paths

/-! Independent specification of simultaneous replacements at two
edges of a cycle and their application to a ten-cycle. -/

@[expose] public section
namespace Erdos64

variable {V : Type}

theorem double_return (graph : SimpleGraph V) (m extra : ℕ) (v : ℕ → V) (size : 3 ≤ m)
    (distinct : ∀ i j, i < m → j < m → v i = v j → i = j)
    (cycle : ∀ i < m, graph.Adj (v i) (v ((i+1)%m)))
    (i j : ℕ) (hi : i < m) (hj : j < m) (apart : i ≠ j)
    (r : graph.Walk (v i) (v ((i+1)%m))) (s : graph.Walk (v j) (v ((j+1)%m)))
    (pr : r.IsPath) (ps : s.IsPath) (sum : r.length + s.length = extra + 2)
    (freshR : ∀ k, 0 < k → k < r.length → ∀ a < m, r.getVert k ≠ v a)
    (freshS : ∀ k, 0 < k → k < s.length → ∀ a < m, s.getVert k ≠ v a)
    (separate : ∀ k l, 0 < k → k < r.length → 0 < l → l < s.length →
      r.getVert k ≠ s.getVert l) :
    ∃ (start : V) (walk : graph.Walk start start), walk.IsCycle ∧ walk.length = m + extra := by
  sorry

def mark_return (graph : SimpleGraph V) (v : ℕ → V) (mark : ℕ) (region : Set V)
    (length : ℕ) : Prop :=
  ∃ q : graph.Walk (v mark) (v ((mark+1)%10)), q.IsPath ∧ q.length = length ∧
    ∀ k, 0 < k → k < length → q.getVert k ∈ region ∧ ∀ i < 10, q.getVert k ≠ v i

theorem decagon_returns (graph : SimpleGraph V) (v : ℕ → V)
    (distinct : ∀ i j, i < 10 → j < 10 → v i = v j → i = j)
    (cycle : ∀ i < 10, graph.Adj (v i) (v ((i+1)%10)))
    (i j : ℕ) (hi : i < 10) (hj : j < 10) (apart : i ≠ j)
    (A B : Set V) (sep : Disjoint A B)
    (i14 : mark_return graph v i A 14)
    (altI : mark_return graph v i A 10 ∨ mark_return graph v i A 12)
    (j14 : mark_return graph v j B 14)
    (altJ : mark_return graph v j B 10 ∨ mark_return graph v j B 12) :
    ∃ (start : V) (walk : graph.Walk start start), walk.IsCycle ∧ walk.length = 32 := by
  sorry

end Erdos64
