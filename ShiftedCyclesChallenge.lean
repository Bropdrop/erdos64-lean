module

public import Mathlib.Combinatorics.SimpleGraph.Paths

/-! Independent statements for two simple cycles oriented from a common
vertex. The first s and t edges are the arcs to be removed. -/

@[expose] public section
namespace Erdos64

def HasDyadicCycle {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ (k : ℕ) (a : V) (w : G.Walk a a), 2 ≤ k ∧ w.IsCycle ∧ w.length = 2^k

variable {V : Type*} {G : SimpleGraph V} {a : V} {p q : G.Walk a a}

theorem shifted_recombine (hp : p.IsCycle) (hq : q.IsCycle) (s t : ℕ)
    (hs : 0 < s) (ht : 0 < t) (hs' : s < p.length) (ht' : t < q.length)
    (finish : p.getVert s = q.getVert t)
    (size : s + t + 3 ≤ p.length + q.length) :
    (∃ x, x ∈ p.support ∧ x ∈ q.support ∧
      x ∉ (p.take s).support ∧ x ∉ (q.take t).support) ∨
    ∃ w : G.Walk (p.getVert s) (p.getVert s), w.IsCycle ∧
      w.length + s + t = p.length + q.length ∧
      (∀ x, x ∈ w.support ↔ x ∈ (p.drop s).support ∨ x ∈ (q.drop t).support) ∧
      (∀ e, e ∈ w.edges ↔ e ∈ (p.drop s).edges ∨ e ∈ (q.drop t).edges) := by
  sorry

theorem shifted_conflict (free : ¬ HasDyadicCycle G) (hp : p.IsCycle) (hq : q.IsCycle)
    (s t i j k l m : ℕ) (hs : 0 < s) (ht : 0 < t)
    (hs' : s < p.length) (ht' : t < q.length) (finish : p.getVert s = q.getVert t)
    (plen : p.length = 2^k + i) (qlen : q.length = 2^l + j)
    (hm : 2 ≤ m) (target : 2^k + i + (2^l + j) = 2^m + s + t) :
    ∃ x, x ∈ p.support ∧ x ∈ q.support ∧
      x ∉ (p.take s).support ∧ x ∉ (q.take t).support := by
  sorry

theorem shifted_dyadic (hp : p.IsCycle) (hq : q.IsCycle) (s t i j k : ℕ)
    (hs : 0 < s) (ht : 0 < t) (hs' : s < p.length) (ht' : t < q.length)
    (finish : p.getVert s = q.getVert t)
    (overlap : ∀ x ∈ p.support, x ∈ q.support →
      x ∈ (p.take s).support ∨ x ∈ (q.take t).support)
    (hk : 1 ≤ k) (plen : p.length = 2^k + i) (qlen : q.length = 2^k + j)
    (balance : i + j = s + t) :
    ∃ w : G.Walk (p.getVert s) (p.getVert s), w.IsCycle ∧ w.length = 2^(k+1) ∧
      ∀ e, e ∈ w.edges ↔ e ∈ (p.drop s).edges ∨ e ∈ (q.drop t).edges := by
  sorry

theorem shifted_cycles (hp : p.IsCycle) (hq : q.IsCycle) (s k : ℕ)
    (common : ∀ u ≤ s, p.getVert u = q.getVert u)
    (exactly : ∀ x ∈ p.support, x ∈ q.support → x ∈ (p.take s).support)
    (hk : 2 ≤ k)
    (lengths :
      (s = 2 ∧ p.length = 2^k + 2 ∧ q.length = 2^k + 2) ∨
      (s = 3 ∧ p.length = 2^k + 2 ∧ q.length = 2^k + 4) ∨
      (s = 3 ∧ p.length = 2^k + 4 ∧ q.length = 2^k + 2) ∨
      (s = 4 ∧ p.length = 2^k + 4 ∧ q.length = 2^k + 4)) :
    HasDyadicCycle G := by
  sorry

end Erdos64
