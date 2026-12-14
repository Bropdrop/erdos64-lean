module

public import K4Cover

/-!
# Placing a power between two caps

The marks z accumulate the lower costs of consecutive sections. A cap
at position i adds r i to the cost of closing a cycle there. Each
intervening section can independently add two. At three suitable marks
two have compatible parity, and the separation between them pays for
the adjustment to one of two consecutive powers of two.
-/

@[expose] public section
namespace Erdos64

private theorem cap_span (z : ℕ → ℕ) (m B : ℕ)
    (cost : ∀ i, i < m → z i + 1 ≤ z (i+1) ∧ z (i+1) ≤ z i + B)
    (i j : ℕ) (ij : i ≤ j) (jm : j ≤ m) :
    z i + (j - i) ≤ z j ∧ z j ≤ z i + (j - i) * B := by
  induction j with
  | zero =>
    have : i = 0 := by omega
    simp [this]
  | succ j ih =>
    by_cases same : i = j + 1
    · simp [same]
    have prev := ih (by omega) (by omega)
    have step := cost j jm
    rw [show j + 1 - i = (j - i) + 1 by omega, Nat.succ_mul]
    omega

/-- The first mark reaching d overshoots it by at most one step. -/
private theorem cap_crossing (z : ℕ → ℕ) (m B d : ℕ) (zero : z 0 = 0)
    (cost : ∀ i, i < m → z i + 1 ≤ z (i+1) ∧ z (i+1) ≤ z i + B)
    (reach : d ≤ z m) : ∃ i ≤ m, d ≤ z i ∧ z i ≤ d + B := by
  induction m with
  | zero => exact ⟨0, le_rfl, reach, by omega⟩
  | succ m ih =>
    by_cases before : d ≤ z m
    · obtain ⟨i, hi, lo, up⟩ := ih (fun i h => cost i (by omega)) before
      exact ⟨i, by omega, lo, up⟩
    have := cost m (by omega)
    exact ⟨m+1, le_rfl, reach, by omega⟩

private theorem cap_adjust (z r : ℕ → ℕ) (m B T i j : ℕ)
    (cost : ∀ l, l < m → z l + 1 ≤ z (l+1) ∧ z (l+1) ≤ z l + B)
    (caps : ∀ l, l ≤ m → 1 ≤ r l ∧ r l ≤ B)
    (big : 64 * B ^ 2 ≤ T) (even : T % 2 = 0)
    (im : i ≤ m) (jm : j ≤ m)
    (same : (z i + r i) % 2 = (z j + r j) % 2)
    (lo : z i + T ≤ z j + 9 * B) (hi : z j + 2 * B ≤ z i + T) :
    i < j ∧ ∃ t ≤ j - i, z j - z i + r i + r j + 2 * t = T := by
  have ci := caps i im
  have cj := caps j jm
  have pos : 1 ≤ B := by omega
  have sq : B ≤ B ^ 2 := by rw [pow_two]; exact Nat.le_mul_of_pos_right _ pos
  have gap : z i + 9 * B ^ 2 < z j := by omega
  have ij : i < j := by
    by_contra! bad
    have := (cap_span z m B cost j i bad im).1
    omega
  have enough : 9 * B ≤ j - i := by
    have span := (cap_span z m B cost i j ij.le jm).2
    by_contra! short
    have bound := Nat.mul_le_mul_right B short.le
    rw [Nat.mul_assoc, ← pow_two] at bound
    omega
  exact ⟨ij, (T - (z j - z i + r i + r j)) / 2, by omega, by omega⟩

/-- Among the marks near 0, P - 4B and 2(P - 4B), two can be
closed to reach exactly P or 2P using at most one increment per section. -/
theorem cap_placement (z r : ℕ → ℕ) (m B k : ℕ) (zero : z 0 = 0)
    (cost : ∀ i, i < m → z i + 1 ≤ z (i+1) ∧ z (i+1) ≤ z i + B)
    (caps : ∀ i, i ≤ m → 1 ≤ r i ∧ r i ≤ B)
    (big : 64 * B ^ 2 ≤ 2 ^ k) (many : 2 * 2 ^ k ≤ m) :
    ∃ i j t : ℕ, i < j ∧ j ≤ m ∧ t ≤ j - i ∧
      (z j - z i + r i + r j + 2*t = 2 ^ k ∨
       z j - z i + r i + r j + 2*t = 2 ^ (k+1)) := by
  have pos := (caps 0 (Nat.zero_le m)).1.trans (caps 0 (Nat.zero_le m)).2
  have sq : B ≤ B ^ 2 := by rw [pow_two]; exact Nat.le_mul_of_pos_right _ pos
  have even : 2 ^ k % 2 = 0 := by
    cases k with
    | zero => simp only [pow_zero] at big; omega
    | succ k => rw [pow_succ]; omega
  have span := (cap_span z m B cost 0 m (Nat.zero_le m) le_rfl).1
  obtain ⟨a, am, al, au⟩ := cap_crossing z m B (2 ^ k - 4 * B) zero cost (by omega)
  obtain ⟨b, bm, bl, bu⟩ := cap_crossing z m B (2 * (2 ^ k - 4 * B)) zero cost (by omega)
  have pair : (z 0 + r 0) % 2 = (z a + r a) % 2 ∨
      (z a + r a) % 2 = (z b + r b) % 2 ∨
      (z 0 + r 0) % 2 = (z b + r b) % 2 := by omega
  rcases pair with h | h | h
  · obtain ⟨lt, t, ht, hit⟩ := cap_adjust z r m B _ 0 a cost caps big even
      (Nat.zero_le m) am h (by omega) (by omega)
    exact ⟨0, a, t, lt, am, ht, .inl hit⟩
  · obtain ⟨lt, t, ht, hit⟩ := cap_adjust z r m B _ a b cost caps big even
      am bm h (by omega) (by omega)
    exact ⟨a, b, t, lt, bm, ht, .inl hit⟩
  · obtain ⟨lt, t, ht, hit⟩ := cap_adjust z r m B (2 ^ k * 2) 0 b cost caps
      (by omega) (by omega) (Nat.zero_le m) bm h (by omega) (by omega)
    exact ⟨0, b, t, lt, bm, ht, .inr (by rwa [pow_succ])⟩

/-- Apply the placement to a family of actual simple cycles obtained
by capping any consecutive run and selecting its increments. -/
theorem cap_dyadic {V : Type} (G : SimpleGraph V)
    (z r : ℕ → ℕ) (m B k : ℕ) (zero : z 0 = 0)
    (cost : ∀ i, i < m → z i + 1 ≤ z (i+1) ∧ z (i+1) ≤ z i + B)
    (caps : ∀ i, i ≤ m → 1 ≤ r i ∧ r i ≤ B)
    (big : 64 * B ^ 2 ≤ 2 ^ k) (many : 2 * 2 ^ k ≤ m)
    (cycles : ∀ i j t : ℕ, i < j → j ≤ m → t ≤ j - i →
      ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = z j - z i + r i + r j + 2*t) :
    HasDyadicCycle G := by
  obtain ⟨i, j, t, ij, jm, ht, hit⟩ := cap_placement z r m B k zero cost caps big many
  obtain ⟨v, p, hp, len⟩ := cycles i j t ij jm ht
  have hk : 2 ≤ k := by
    by_contra! lt
    have up := Nat.pow_le_pow_right (by decide : 0 < 2) (show k ≤ 1 by omega)
    have pos := (caps 0 (Nat.zero_le m)).1.trans (caps 0 (Nat.zero_le m)).2
    have sq : B ≤ B ^ 2 := by rw [pow_two]; exact Nat.le_mul_of_pos_right _ pos
    rw [pow_one] at up
    omega
  exact hit.elim (fun h => ⟨k, v, p, hk, hp, len.trans h⟩)
    (fun h => ⟨k + 1, v, p, by omega, hp, len.trans h⟩)

end Erdos64
