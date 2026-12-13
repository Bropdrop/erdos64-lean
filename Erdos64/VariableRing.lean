module

public import Erdos64.TerminalCut

/-!
# Expanding a cycle through blocks of different lengths

A block lists the vertices contributed by a single visit, including
both endpoints of the chosen internal route. Distinct visits have
distinct images, so flattening the blocks cannot repeat a vertex.
-/

@[expose] public section

namespace Erdos64

structure VariableRing {V W : Type} (G : SimpleGraph V) (π : V → W) (n : ℕ) where
  length : ℕ → ℕ
  pos : ∀ i, i < n → 0 < length i
  vertex : ℕ → ℕ → V
  within : ∀ i, i < n → ∀ j, j < length i → π (vertex i j) = π (vertex i 0)
  separate : ∀ i j, i < n → j < n → π (vertex i 0) = π (vertex j 0) → i = j
  inj : ∀ i, i < n → ∀ j k, j < length i → k < length i → vertex i j = vertex i k → j = k
  inside : ∀ i, i < n → ∀ j, j + 1 < length i → G.Adj (vertex i j) (vertex i (j+1))
  across : ∀ i, i < n → G.Adj (vertex i (length i - 1)) (vertex ((i+1)%n) 0)

namespace VariableRing

variable {V W : Type} {G : SimpleGraph V} {π : V → W} {n : ℕ}
variable (R : VariableRing G π n)

private def offset (i : ℕ) : ℕ := ∑ k ∈ Finset.range i, R.length k

private theorem step (i : ℕ) : R.offset (i+1) = R.offset i + R.length i :=
  Finset.sum_range_succ R.length i

private theorem mono : Monotone R.offset := by
  apply monotone_nat_of_le_succ
  intro i
  rw [R.step]
  omega

private theorem step_lt {i : ℕ} (hi : i < n) : R.offset i < R.offset (i+1) := by
  rw [R.step]
  exact Nat.lt_add_of_pos_right (R.pos i hi)

private theorem lower {i : ℕ} (hi : i ≤ n) : i ≤ R.offset i := by
  induction i with
  | zero => exact Nat.zero_le _
  | succ i ih => exact Nat.succ_le_of_lt ((ih (by omega)).trans_lt (R.step_lt hi))

private theorem locate {i x : ℕ} (h : x < R.offset i) :
    ∃ j, j < i ∧ R.offset j ≤ x ∧ x < R.offset (j+1) := by
  induction i with
  | zero => simp [offset] at h
  | succ i ih =>
    by_cases hx : x < R.offset i
    · obtain ⟨j,hj,lo,hi⟩ := ih hx
      exact ⟨j,by omega,lo,hi⟩
    · exact ⟨i,by omega,by omega,h⟩

private noncomputable def flat (x : ℕ) : V :=
  if hx : x < R.offset n then
    let i := (R.locate hx).choose
    R.vertex i (x - R.offset i)
  else R.vertex 0 0

private theorem at_block {i x : ℕ} (hi : i < n) (lo : R.offset i ≤ x)
    (up : x < R.offset (i+1)) : R.flat x = R.vertex i (x - R.offset i) := by
  have hx := up.trans_le (R.mono hi)
  have spec := (R.locate hx).choose_spec
  have he : (R.locate hx).choose = i := by
    rcases lt_trichotomy (R.locate hx).choose i with h|h|h
    · exact False.elim ((spec.2.2.trans_le ((R.mono h).trans lo)).false)
    · exact h
    · exact False.elim ((up.trans_le ((R.mono h).trans spec.2.1)).false)
  simp only [flat, dite_eq_left hx, he]

private theorem flat_inj {x y : ℕ} (hx : x < R.offset n) (hy : y < R.offset n)
    (he : R.flat x = R.flat y) : x = y := by
  obtain ⟨i, hi, ha, hb⟩ := R.locate hx
  obtain ⟨j, hj, hc, hd⟩ := R.locate hy
  rw [R.at_block hi ha hb, R.at_block hj hc hd] at he
  rw [R.step] at hb hd
  have hx' : x - R.offset i < R.length i := by omega
  have hy' : y - R.offset j < R.length j := by omega
  have hπ := congrArg π he
  rw [R.within i hi _ hx', R.within j hj _ hy'] at hπ
  obtain rfl := R.separate _ _ hi hj hπ
  have := R.inj _ hi _ _ hx' hy' he
  omega

private theorem next_start {i : ℕ} (hi : i < n) :
    R.offset (i+1) % R.offset n = R.offset ((i+1) % n) := by
  by_cases h : i+1 = n
  · rw [h, Nat.mod_self, Nat.mod_self]
    simp [offset]
  · have lt : i+1 < n := by omega
    have hoff := (R.step_lt lt).trans_le (R.mono lt)
    rw [Nat.mod_eq_of_lt hoff, Nat.mod_eq_of_lt lt]

private theorem flat_adjacent (x : ℕ) (hx : x < R.offset n) :
    G.Adj (R.flat x) (R.flat ((x+1) % R.offset n)) := by
  obtain ⟨i,hi,lo,up⟩ := R.locate hx
  rw [R.at_block hi lo up]
  by_cases h : x+1 = R.offset (i+1)
  · have hn := Nat.mod_lt (i+1) (show 0 < n by omega)
    have last : x - R.offset i = R.length i - 1 := by rw [R.step] at h; omega
    rw [last, h, R.next_start hi, R.at_block hn le_rfl (R.step_lt hn), Nat.sub_self]
    exact R.across i hi
  · have lt : x + 1 < R.offset (i+1) := by omega
    rw [Nat.mod_eq_of_lt (lt.trans_le (R.mono hi)), R.at_block hi (by omega) lt,
      show x + 1 - R.offset i = x - R.offset i + 1 by omega]
    exact R.inside i hi _ (by rw [R.step] at lt; omega)

/-- The full cyclic enumeration has exactly the sum of the block lengths. -/
private noncomputable def expand (hn : 3 ≤ ∑ i ∈ Finset.range n, R.length i) :
    CycleSequence G.Adj (∑ i ∈ Finset.range n, R.length i) where
  length_ge := hn
  vertex := R.flat
  vertex_injective := R.flat_inj
  adjacent := R.flat_adjacent

theorem exists_isCycle_of_sum (hn : 3 ≤ ∑ i ∈ Finset.range n, R.length i) :
    ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = ∑ i ∈ Finset.range n, R.length i :=
  (R.expand hn).exists_isCycle

theorem exists_isCycle (hn : 3 ≤ n) :
    ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = ∑ i ∈ Finset.range n, R.length i :=
  (R.expand (hn.trans (R.lower le_rfl))).exists_isCycle

end VariableRing
end Erdos64
