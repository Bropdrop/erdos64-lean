module

public import CycleTransfer

@[expose] public section

/-!
A cyclic list of disjoint blocks containing one or two vertices.  Incoming
and outgoing edges may use the same vertex. The flattening below gives a
simple cycle and remembers exactly which steps were inside a block.
-/

namespace Erdos64

structure PairRing {V W : Type} (G : SimpleGraph V) (π : V → W) (m : ℕ) where
  size : 3 ≤ m
  enter : ℕ → V
  leave : ℕ → V
  within : ∀ i, i < m → π (enter i) = π (leave i)
  separate : ∀ i j, i < m → j < m → π (enter i) = π (enter j) → i = j
  inside : ∀ i, i < m → enter i ≠ leave i → G.Adj (enter i) (leave i)
  across : ∀ i, i < m → G.Adj (leave i) (enter ((i+1) % m))

namespace PairRing

variable {V W : Type} {G : SimpleGraph V} {π : V → W} {m : ℕ}
variable (R : PairRing G π m)

open scoped Classical in
noncomputable def offset : ℕ → ℕ
  | 0 => 0
  | i+1 => offset i + if R.enter i = R.leave i then 1 else 2

theorem step (i : ℕ) : R.offset (i+1) = R.offset i +
    (by classical exact if R.enter i = R.leave i then 1 else 2 : ℕ) := by
  rw [offset]

theorem strict : StrictMono R.offset := by
  apply strictMono_nat_of_lt_succ
  intro i
  rw [step]
  split <;> omega

theorem bounds (n : ℕ) : n ≤ R.offset n ∧ R.offset n ≤ n + n := by
  induction n with
  | zero => simp [offset]
  | succ n ih => rw [step]; split <;> omega

theorem locate {n x : ℕ} (h : x < R.offset n) :
    ∃ i, i < n ∧ R.offset i ≤ x ∧ x < R.offset (i+1) := by
  induction n with
  | zero => simp [offset] at h
  | succ n ih =>
    by_cases hx : x < R.offset n
    · obtain ⟨i, hi, hlo, hhi⟩ := ih hx
      exact ⟨i, by omega, hlo, hhi⟩
    · exact ⟨n, by omega, by omega, h⟩

theorem unique {i j x : ℕ} (hx : R.offset i ≤ x) (hx' : x < R.offset (i+1))
    (hy : R.offset j ≤ x) (hy' : x < R.offset (j+1)) : i = j := by
  rcases lt_trichotomy i j with h|h|h
  · have := R.strict.monotone (show i+1 ≤ j from h)
    omega
  · exact h
  · have := R.strict.monotone (show j+1 ≤ i from h)
    omega

noncomputable def vertex (x : ℕ) : V :=
  if h : x < R.offset m then
    let i := (R.locate h).choose
    if x = R.offset i then R.enter i else R.leave i
  else R.enter 0

theorem at_block {i x : ℕ} (hi : i < m) (hlo : R.offset i ≤ x)
    (hhi : x < R.offset (i+1)) :
    R.vertex x = if x = R.offset i then R.enter i else R.leave i := by
  have hx := lt_of_lt_of_le hhi (R.strict.monotone hi)
  have hs := (R.locate hx).choose_spec
  have he := R.unique hs.2.1 hs.2.2 hlo hhi
  simp only [vertex, dite_eq_left hx, he]

theorem at_start {i : ℕ} (hi : i < m) : R.vertex (R.offset i) = R.enter i := by
  rw [R.at_block hi le_rfl (R.strict (Nat.lt_succ_self i)), ite_eq_left rfl]

theorem proj {i x : ℕ} (hi : i < m) (hlo : R.offset i ≤ x)
    (hhi : x < R.offset (i+1)) : π (R.vertex x) = π (R.enter i) := by
  rw [R.at_block hi hlo hhi]
  split
  · rfl
  · exact (R.within i hi).symm

/-- Two different positions projecting to the same point are consecutive,
even in the linear enumeration. In particular there are no matching chords. -/
theorem same_block {x y : ℕ} (hx : x < R.offset m) (hy : y < R.offset m)
    (hp : π (R.vertex x) = π (R.vertex y)) (hlt : x < y) :
    y = x + 1 ∧ G.Adj (R.vertex x) (R.vertex y) := by
  obtain ⟨i, hi, ha, hb⟩ := R.locate hx
  obtain ⟨j, hj, hc, hd⟩ := R.locate hy
  rw [R.proj hi ha hb, R.proj hj hc hd] at hp
  obtain rfl := R.separate i j hi hj hp
  rw [R.at_block hi ha hb, R.at_block hi hc hd]
  rw [R.step] at hd
  split at hd
  · omega
  · rename_i h
    rw [ite_eq_left (show x = R.offset i by omega), ite_eq_right (show y ≠ R.offset i by omega)]
    exact ⟨by omega, R.inside i hi h⟩

theorem inj {x y : ℕ} (hx : x < R.offset m) (hy : y < R.offset m)
    (h : R.vertex x = R.vertex y) : x = y := by
  rcases lt_trichotomy x y with hlt|he|hlt
  · exact False.elim ((R.same_block hx hy (congrArg π h) hlt).2.ne h)
  · exact he
  · exact False.elim ((R.same_block hy hx (congrArg π h.symm) hlt).2.ne h.symm)

theorem next_start {i : ℕ} (hi : i < m) :
    R.offset (i+1) % R.offset m = R.offset ((i+1) % m) := by
  by_cases h : i+1 = m
  · rw [h, Nat.mod_self, Nat.mod_self, offset]
  · have lt : i+1 < m := by omega
    rw [Nat.mod_eq_of_lt (R.strict lt), Nat.mod_eq_of_lt lt]

include R in
theorem next_ne {i : ℕ} (hi : i < m) : i ≠ (i+1) % m := by
  have := R.size
  by_cases h : i+1 = m
  · rw [h, Nat.mod_self]; omega
  · rw [Nat.mod_eq_of_lt (show i+1 < m by omega)]; omega

theorem last_edge {i x : ℕ} (hi : i < m) (he : x+1 = R.offset (i+1)) :
    G.Adj (R.vertex x) (R.vertex ((x+1) % R.offset m)) ∧
      π (R.vertex x) ≠ π (R.vertex ((x+1) % R.offset m)) := by
  have hn := Nat.mod_lt (i+1) (show 0 < m by have := R.size; omega)
  have hl : R.offset i < R.offset (i+1) := R.strict (Nat.lt_succ_self i)
  have hx : R.vertex x = R.leave i := by
    rw [R.at_block hi (by omega) (by omega)]
    split
    · rw [R.step] at he
      split at he
      · assumption
      · omega
    · rfl
  rw [hx, he, R.next_start hi, R.at_start hn, ← R.within i hi]
  exact ⟨R.across i hi, fun h => R.next_ne hi (R.separate _ _ hi hn h)⟩

theorem first_edge {i x : ℕ} (hi : i < m) (ha : R.offset i ≤ x)
    (hb : x+1 < R.offset (i+1)) :
    G.Adj (R.vertex x) (R.vertex ((x+1) % R.offset m)) ∧
      π (R.vertex x) = π (R.vertex ((x+1) % R.offset m)) := by
  have hy := lt_of_lt_of_le hb (R.strict.monotone hi)
  rw [Nat.mod_eq_of_lt hy]
  have hp := (R.proj hi ha (by omega)).trans (R.proj hi (by omega) hb).symm
  exact ⟨(R.same_block (by omega) hy hp (by omega)).2, hp⟩

noncomputable def expand : CycleSequence G.Adj (R.offset m) where
  length_ge := R.size.trans (R.bounds m).1
  vertex := R.vertex
  vertex_injective := R.inj
  adjacent := by
    intro x hx
    obtain ⟨i, hi, ha, hb⟩ := R.locate hx
    by_cases he : x+1 = R.offset (i+1)
    · exact (R.last_edge hi he).1
    · exact (R.first_edge hi ha (by omega)).1

end PairRing
end Erdos64
