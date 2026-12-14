module

public import Mathlib.Algebra.BigOperators.Group.List.Basic
public import Mathlib.Combinatorics.SimpleGraph.Paths

/-! Independent interval, signed charge, and tetrahedral join specifications.
The indices 0, 1, 2, 3 encode orders 1, 3, 7, 15. A true bit uses
the singleton incidence in the larger pieces. -/

@[expose] public section
namespace Erdos64

def HasDyadicCycle {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ (k : ℕ) (x : V) (w : G.Walk x x), 2 ≤ k ∧ w.IsCycle ∧ w.length = 2 ^ k

def circuitLower (t : Fin 4 × Bool) : ℕ :=
  if t.1 = 0 then 1 else if t.1 = 1 then 2 else
    if t.1 = 2 then (if t.2 then 3 else 4) else (if t.2 then 4 else 6)

def circuitUpper (t : Fin 4 × Bool) : ℕ :=
  if t.1 = 0 then 1 else if t.1 = 1 then 3 else if t.1 = 2 then 7 else 15

def circuitCharge (t : Fin 4 × Bool) : ℤ :=
  if t.1 = 3 then (if t.2 then -7 else -3) else
    if t.1 = 2 ∧ t.2 then -1 else 1

theorem circuit_reaches (ts : List (Fin 4 × Bool)) (m : ℕ) :
    (∃ ns : List ℕ, List.Forall₂ (fun t n => circuitLower t ≤ n ∧ n ≤ circuitUpper t)
      ts ns ∧ ns.sum = m) ↔
    (ts.map circuitLower).sum ≤ m ∧ m ≤ (ts.map circuitUpper).sum := by
  sorry

theorem circuit_costs (ts : List (Fin 4 × Bool)) :
    (ts.map circuitCharge).sum =
      2 * ((ts.map circuitLower).sum : ℤ) - ((ts.map circuitUpper).sum : ℤ) := by
  sorry

theorem circuit_dyadic {V : Type*} (G : SimpleGraph V) (ts : List (Fin 4 × Bool))
    (cycles : ∀ ns : List ℕ, List.Forall₂ (fun t n => circuitLower t ≤ n ∧ n ≤ circuitUpper t)
      ts ns → ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = ns.sum)
    (cheap : (ts.map circuitCharge).sum ≤ 2) : HasDyadicCycle G := by
  sorry

theorem circuit_cost_ge_three {V : Type*} (G : SimpleGraph V) (ts : List (Fin 4 × Bool))
    (cycles : ∀ ns : List ℕ, List.Forall₂ (fun t n => circuitLower t ≤ n ∧ n ≤ circuitUpper t)
      ts ns → ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = ns.sum)
    (free : ¬ HasDyadicCycle G) : 3 ≤ (ts.map circuitCharge).sum := by
  sorry

theorem circuit_joins (a b c : Fin 4 × Bool) (ab : a.1 ≤ b.1) (bc : b.1 ≤ c.1) :
    (∀ m ∈ ([4, 8, 16, 32] : List ℕ), ¬ ∃ ns : List ℕ, List.Forall₂
      (fun t n => circuitLower t ≤ n ∧ n ≤ circuitUpper t) [a,b,c] ns ∧ ns.sum = m) ↔
    a.1 = 0 ∧ ((b.1 = 0 ∧ c.1 = 0) ∨ (b.1 = 1 ∧ c.1 = 1) ∨
      (b = (2, false) ∧ c = (2, false))) := by
  sorry

end Erdos64
