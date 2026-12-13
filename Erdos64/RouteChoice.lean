module

public import Erdos64.RouteRing
public import Erdos64.RouteArithmetic
public import Erdos64.TerminalOpening

/-!
# A simple cycle from independent changes of route

Weights count vertices on the local paths. The increase in each region
is measured in units of a common step. If this step is a power of two
dividing the short total, the next power of two is in the same lattice.
-/

@[expose] public section
namespace Erdos64.RouteRing

open Finset
variable {V W : Type} {G : SimpleGraph V} {π : V → W} {n : ℕ} (D : RouteRing G π n)

/-- A specified power is attainable under the local no-gap inequalities. -/
theorem target {step : ℕ} (a d : ℕ → ℕ)
    (paths : ∀ i, i < n → D.route i (a i) ∧ D.route i (a i + step * d i))
    (gap : ∀ i, i < n → d i ≤ 1 + ∑ j ∈ (range n).filter (fun j => d j < d i), d j)
    (k : ℕ) (hk : 2 ≤ k) (lo : (∑ i ∈ range n, a i) ≤ 2^k)
    (hi : 2^k ≤ (∑ i ∈ range n, a i) + step * (∑ i ∈ range n, d i))
    (pos : 0 < step) (cong : step ∣ (2^k - ∑ i ∈ range n, a i)) :
    ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = 2^k := by
  obtain ⟨w,hchoice,total⟩ := route_sum a d gap k lo hi pos cong
  have good : ∀ i, i < n → D.route i (w i) := by
    intro i hi'
    rcases hchoice i hi' with e|e
    · exact e.symm ▸ (paths i hi').1
    · exact e.symm ▸ (paths i hi').2
  have big : 3 ≤ ∑ i ∈ range n, w i := by
    rw [total]
    exact le_trans (by decide : 3 ≤ 2^2) (Nat.pow_le_pow_right (by decide) hk)
  simpa only [total] using D.realize w good big

/-- The short weight is at least three. Any power-of-two step dividing
it also divides the next power. When the step is smaller than the next
power, the preceding power is at most the short weight minus one step. -/
private theorem bracket (A s U : ℕ) (low : 3 ≤ A) (grid : 2^s ∣ A)
    (wide : 2 * (A - 2^s) ≤ U) (base : A ≤ U) :
    ∃ k : ℕ, 2 ≤ k ∧ A ≤ 2^k ∧ 2^k ≤ U ∧ 2^s ∣ (2^k - A) := by
  let j := Nat.log 2 (A-1)
  have small : 2^j ≤ A-1 := Nat.pow_log_le_self 2 (by omega)
  have big : A ≤ 2^(j+1) := by
    have e : A-1 + 1 = A := by omega
    exact e ▸ Nat.lt_pow_succ_log_self (b := 2) (by decide) (A-1)
  have hj : 1 ≤ j := Nat.le_log_of_pow_le (by decide) (by omega)
  have power : 2^s ≤ A := Nat.le_of_dvd (by omega) grid
  have hs : s ≤ j+1 := by
    by_contra! h
    have bound : 2^((j+1)+1) ≤ 2^s := Nat.pow_le_pow_right (by decide) h
    rw [pow_succ] at bound
    have hp : 0 < (2:ℕ)^(j+1) := by positivity
    omega
  refine ⟨j+1,Nat.succ_le_succ hj,big,?_,Nat.dvd_sub (pow_dvd_pow 2 hs) grid⟩
  rcases eq_or_lt_of_le hs with h|h
  · rw [← h]
    exact power.trans base
  have hd : 2^s ∣ A - 2^j := Nat.dvd_sub grid (pow_dvd_pow 2 (Nat.le_of_lt_succ h))
  have := Nat.le_of_dvd (by omega : 0 < A - 2^j) hd
  rw [pow_succ]
  omega

/-- Sufficient inequalities using only the two routes in each region.
No exponent or dyadic cycle is supplied. Step two allows changes of
merge depth in shortest-path trees. Zero increments are permitted. -/
theorem force (s : ℕ) (a d : ℕ → ℕ)
    (paths : ∀ i, i < n → D.route i (a i) ∧ D.route i (a i + 2^s * d i))
    (gap : ∀ i, i < n → d i ≤ 1 + ∑ j ∈ (range n).filter (fun j => d j < d i), d j)
    (low : 3 ≤ ∑ i ∈ range n, a i) (grid : 2^s ∣ (∑ i ∈ range n, a i))
    (wide : 2 * ((∑ i ∈ range n, a i) - 2^s) ≤
      (∑ i ∈ range n, a i) + 2^s * (∑ i ∈ range n, d i)) :
    HasDyadicCycle G := by
  obtain ⟨k,hk,lo,hi,cong⟩ := bracket _ s _ low grid wide (Nat.le_add_right _ _)
  obtain ⟨v,p,hp,hl⟩ := D.target a d paths gap k hk lo hi (by positivity) cong
  exact ⟨k,v,p,hk,hp,hl⟩

/-- Open the forced cycle in the induced graph away from the root. -/
theorem terminal (s : ℕ) (a d : ℕ → ℕ)
    (paths : ∀ i, i < n → D.route i (a i) ∧ D.route i (a i + 2^s * d i))
    (gap : ∀ i, i < n → d i ≤ 1 + ∑ j ∈ (range n).filter (fun j => d j < d i), d j)
    (low : 3 ≤ ∑ i ∈ range n, a i) (grid : 2^s ∣ (∑ i ∈ range n, a i))
    (wide : 2 * ((∑ i ∈ range n, a i) - 2^s) ≤
      (∑ i ∈ range n, a i) + 2^s * (∑ i ∈ range n, d i))
    (r : V) (free : ¬ HasDyadicCycle (G.induce {v | v ≠ r})) :
    ∃ (k : ℕ) (x y : {v : V // v ≠ r}) (p : (G.induce {v | v ≠ r}).Walk x y),
      2 ≤ k ∧ G.Adj r x.val ∧ G.Adj r y.val ∧ x ≠ y ∧ p.IsPath ∧ p.length + 2 = 2^k :=
  terminal_opening r (D.force s a d paths gap low grid wide) free

end Erdos64.RouteRing
