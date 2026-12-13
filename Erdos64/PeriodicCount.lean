module

public import Erdos64.TerminalCut

/-!
# Counting scheduled turns of a terminal path

Count the multiples in an interval by the difference of the two
quotients at its endpoints. The closing turn is unrestricted.
-/

@[expose] public section
namespace Erdos64
open Finset

private theorem scheduled_count (d n j : ℕ) (hd : d = 3 ∨ d = 4)
    (f : ℕ → Prop) [DecidablePred f] (h : ∀ i, i < n → (f i ↔ (j+i+1)%d=0)) :
    ((range n).filter f).card + j / d = (j+n) / d := by
  induction n with
  | zero => simp
  | succ n ih =>
    specialize ih (fun i hi => h i (by omega))
    rw [range_add_one, filter_insert]
    have fresh : n ∉ (range n).filter f := by simp
    by_cases hf : f n
    · rw [ite_eq_left hf, card_insert_of_notMem fresh]
      have := (h n (by omega)).mp hf
      rcases hd with rfl | rfl <;> omega
    · rw [ite_eq_right hf]
      have := mt (h n (by omega)).mpr hf
      rcases hd with rfl | rfl <;> omega

/-- Count the scheduled turns, omitting the closing one. -/
theorem third_count (n j : ℕ) (f : ℕ → Prop) [DecidablePred f]
    (h : ∀ i, i < n-1 → (f i ↔ (j+i+1)%3=0)) :
    (n-1)/3 ≤ ((range (n-1)).filter f).card ∧ ((range (n-1)).filter f).card ≤ (n+1)/3 := by
  have := scheduled_count 3 (n-1) j (Or.inl rfl) f h
  omega

/-- Count the scheduled turns and allow the closing one to be counted too. -/
theorem periodic_count (n j : ℕ) (f : ℕ → Prop) [DecidablePred f]
    (h : ∀ i, i < n-1 → (f i ↔ (j+i+1)%4=0)) :
    (n-1)/4 ≤ ((range n).filter f).card ∧ ((range n).filter f).card ≤ (n+2)/4+1 := by
  have e := scheduled_count 4 (n-1) j (Or.inr rfl) f h
  cases n with
  | zero => simp
  | succ n =>
    simp only [Nat.add_sub_cancel] at e
    rw [range_add_one, filter_insert]
    have fresh : n ∉ (range n).filter f := by simp
    split
    · rw [card_insert_of_notMem fresh]
      omega
    · omega

end Erdos64
