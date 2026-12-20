import Std

/-! Arithmetic for the three circuits of DENSITY.md.
The graph argument supplies lists of positive lap counts and the number
of intact turns in each orbit. It also supplies all lengths from c*m to
c*m + 11*i on an orbit (m,i). This file proves that sufficiently many
intact turns force a power of two in one of the intervals. -/

namespace CoverDensity

theorem between (n : Nat) (h : 2 ≤ n) :
    ∃ k : Nat, n ≤ 2^k ∧ 2^k + 2 ≤ 2*n := by
  induction n with
  | zero => omega
  | succ n ih =>
    by_cases hn : 2 ≤ n
    · obtain ⟨k, hk, hk'⟩ := ih hn
      by_cases eq : 2^k = n
      · refine ⟨k+1, ?_⟩
        rw [Nat.pow_succ]
        omega
      · exact ⟨k, by omega, by omega⟩
    · exact ⟨1, by change _ ≤ 2; omega, by change 2 + 2 ≤ _; omega⟩

abbrev Orbit := Nat × Nat

def laps (xs : List Orbit) : Nat := (xs.map Prod.fst).sum
def intact (xs : List Orbit) : Nat := (xs.map Prod.snd).sum

def Hits (c : Nat) (xs : List Orbit) : Prop :=
  ∃ o ∈ xs, ∃ k : Nat, c * o.1 ≤ 2^k ∧ 2^k ≤ c * o.1 + 11 * o.2

theorem orbitSum (c d : Nat)
    (step : ∀ m : Nat, 1 ≤ m → ∃ k : Nat, c*m ≤ 2^k ∧ 2^k + d ≤ 2*(c*m) + 1)
    (xs : List Orbit) (positive : ∀ o ∈ xs, 1 ≤ o.1) (miss : ¬ Hits c xs) :
    11 * intact xs + d * xs.length ≤ c * laps xs := by
  induction xs with
  | nil => simp [intact, laps]
  | cons o xs ih =>
    obtain ⟨k, h₁, h₂⟩ := step o.1 (positive o (by simp))
    have lt : c * o.1 + 11 * o.2 < 2^k := by
      exact Nat.lt_of_not_le (fun h => miss ⟨o, by simp, k, h₁, h⟩)
    have tail := ih (fun v h => positive v (List.mem_cons_of_mem _ h)) (by
      rintro ⟨v, hv, witness⟩
      exact miss ⟨v, List.mem_cons_of_mem _ hv, witness⟩)
    simp only [intact, laps, List.map_cons, List.sum_cons, List.length_cons,
      Nat.mul_add, Nat.mul_one] at tail ⊢
    omega

theorem circuit20 (xs : List Orbit) (pos : ∀ o ∈ xs, 1 ≤ o.1)
    (miss : ¬ Hits 20 xs) : 11 * intact xs + 9 * xs.length ≤ 20 * laps xs := by
  apply orbitSum 20 9 _ xs pos miss
  intro m hm
  obtain ⟨k, h, g⟩ := between (5*m) (by omega)
  refine ⟨k+2, ?_⟩
  rw [Nat.pow_add]
  omega

theorem circuit17 (xs : List Orbit) (pos : ∀ o ∈ xs, 1 ≤ o.1)
    (miss : ¬ Hits 17 xs) : 11 * intact xs + 3 * xs.length ≤ 17 * laps xs := by
  apply orbitSum 17 3 _ xs pos miss
  intro m hm
  obtain ⟨k, h, g⟩ := between (17*m) (by omega)
  exact ⟨k, h, by omega⟩

/-- Count all orbits, preserving the stronger bound when there is more
than one per circuit. Positive degree implies all three lists are nonempty. -/
theorem necessary (n M : Nat) (x y z : List Orbit)
    (hx : ∀ o ∈ x, 1 ≤ o.1) (hy : ∀ o ∈ y, 1 ≤ o.1) (hz : ∀ o ∈ z, 1 ≤ o.1)
    (lx : laps x = n) (ly : laps y = n) (lz : laps z = n)
    (count : intact x + intact y + intact z + 2*M = 14*n)
    (noX : ¬ Hits 20 x) (noY : ¬ Hits 20 y) (noZ : ¬ Hits 17 z) :
    97*n + 9*x.length + 9*y.length + 3*z.length ≤ 22*M := by
  have tx := circuit20 x hx noX
  have ty := circuit20 y hy noY
  have tz := circuit17 z hz noZ
  omega

end CoverDensity
