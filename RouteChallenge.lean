module

public import Mathlib.Combinatorics.SimpleGraph.Finite
public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Independent Mathlib-only specifications for paths in distinct fibres. -/
@[expose] public section
namespace Erdos64

def HasDyadicCycle {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ (k : ℕ) (v : V) (p : G.Walk v v), 2 ≤ k ∧ p.IsCycle ∧ p.length = 2^k

structure RouteRing {V W : Type} (G : SimpleGraph V) (π : V → W) (n : ℕ) where
  enter : ℕ → V
  leave : ℕ → V
  within : ∀ i, i < n → π (enter i) = π (leave i)
  separate : ∀ i j, i < n → j < n → π (enter i) = π (enter j) → i = j
  link : ∀ i, i < n → G.Adj (leave i) (enter ((i+1)%n))

namespace RouteRing
open Finset
variable {V W : Type} {G : SimpleGraph V} {π : V → W} {n : ℕ} (D : RouteRing G π n)

def route (i w : ℕ) : Prop :=
  ∃ p : G.Walk (D.enter i) (D.leave i), p.IsPath ∧
    (∀ v ∈ p.support, π v = π (D.enter i)) ∧ p.length + 1 = w

theorem realize (w : ℕ → ℕ) (good : ∀ i, i < n → D.route i (w i))
    (big : 3 ≤ ∑ i ∈ range n, w i) :
    ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = ∑ i ∈ range n, w i := by
  sorry

theorem target {step : ℕ} (a d : ℕ → ℕ)
    (paths : ∀ i, i < n → D.route i (a i) ∧ D.route i (a i + step * d i))
    (gap : ∀ i, i < n → d i ≤ 1 + ∑ j ∈ (range n).filter (fun j => d j < d i), d j)
    (k : ℕ) (hk : 2 ≤ k) (lo : (∑ i ∈ range n, a i) ≤ 2^k)
    (hi : 2^k ≤ (∑ i ∈ range n, a i) + step * (∑ i ∈ range n, d i))
    (pos : 0 < step) (cong : step ∣ (2^k - ∑ i ∈ range n, a i)) :
    ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = 2^k := by
  sorry

theorem force (s : ℕ) (a d : ℕ → ℕ)
    (paths : ∀ i, i < n → D.route i (a i) ∧ D.route i (a i + 2^s * d i))
    (gap : ∀ i, i < n → d i ≤ 1 + ∑ j ∈ (range n).filter (fun j => d j < d i), d j)
    (low : 3 ≤ ∑ i ∈ range n, a i) (grid : 2^s ∣ (∑ i ∈ range n, a i))
    (wide : 2 * ((∑ i ∈ range n, a i) - 2^s) ≤
      (∑ i ∈ range n, a i) + 2^s * (∑ i ∈ range n, d i)) :
    HasDyadicCycle G := by
  sorry

theorem terminal (s : ℕ) (a d : ℕ → ℕ)
    (paths : ∀ i, i < n → D.route i (a i) ∧ D.route i (a i + 2^s * d i))
    (gap : ∀ i, i < n → d i ≤ 1 + ∑ j ∈ (range n).filter (fun j => d j < d i), d j)
    (low : 3 ≤ ∑ i ∈ range n, a i) (grid : 2^s ∣ (∑ i ∈ range n, a i))
    (wide : 2 * ((∑ i ∈ range n, a i) - 2^s) ≤
      (∑ i ∈ range n, a i) + 2^s * (∑ i ∈ range n, d i))
    (r : V) (free : ¬ HasDyadicCycle (G.induce {v | v ≠ r})) :
    ∃ (k : ℕ) (x y : {v : V // v ≠ r}) (p : (G.induce {v | v ≠ r}).Walk x y),
      2 ≤ k ∧ G.Adj r x.val ∧ G.Adj r y.val ∧ x ≠ y ∧ p.IsPath ∧ p.length + 2 = 2^k := by
  sorry

end RouteRing
end Erdos64
