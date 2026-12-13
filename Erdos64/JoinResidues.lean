module

public import Erdos64.OddJoins
public import Mathlib.Data.ZMod.Basic
public import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Abel

/-!
# Residues from disjoint pairs of free arc choices

The reachable lengths for each of the two boundary bits form a
finite set of residues. If both sets fail to grow across a choice,
four translated subsets must be equalities. This forces the previous
set to be invariant under translation by twice the join width.
For a width coprime to the half-modulus the orbit has full size.
-/

@[expose] public section
namespace Erdos64

/-- Length through positions 0 to m − 1, with the left boundary bit
fixed to false and right boundary bit r. All twists are allowed. -/
def joined_length (w : ℕ → ℕ) (b : ℕ → Bool) (d : ℕ → Bool → ℕ)
    (x : ℕ → Bool) (m : ℕ) (r : Bool) : ℕ :=
  (∑ i ∈ Finset.range m, (d i (x i) +
    odd_join (w i) (b i) (if i = 0 then false else x (i-1)) (x i))) +
    odd_join (w m) (b m) (if m = 0 then false else x (m-1)) r

namespace JoinResidues
open Finset

variable {n : ℕ}

private theorem orbit (S : Finset (ZMod (2*n))) (w : ℕ) (hw : n.Coprime w)
    (s : S.Nonempty) (step : ∀ z ∈ S, z + 2 * (w : ZMod (2*n)) ∈ S) :
    n ≤ S.card := by
  obtain ⟨x, hx⟩ := s
  have all (k : ℕ) : x + ((2*(w*k) : ℕ) : ZMod (2*n)) ∈ S := by
    induction k with
    | zero => simpa
    | succ k ih =>
      simpa only [Nat.mul_succ, Nat.mul_add, Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat,
        add_assoc] using step _ ih
  have h : (range n).card ≤ S.card := by
    apply card_le_card_of_injOn (fun k => x + ((2*(w*k) : ℕ) : ZMod (2*n)))
    · intro k _
      exact all k
    · intro k hk l hl e
      have e' := (ZMod.natCast_eq_natCast_iff _ _ _).mp (add_left_cancel e)
      have hkl := Nat.ModEq.cancel_left_of_coprime hw
        (Nat.ModEq.mul_left_cancel' (by decide : 2 ≠ 0) e')
      simpa only [Nat.ModEq, Nat.mod_eq_of_lt (mem_range.mp hk),
        Nat.mod_eq_of_lt (mem_range.mp hl)] using hkl
  rwa [card_range] at h

private theorem shifted {A B : Finset (ZMod (2*n))} {a : ZMod (2*n)}
    (step : ∀ x ∈ A, x + a ∈ B) :
    A.card ≤ B.card ∧ (B.card ≤ A.card → ∀ x, x ∈ A ↔ x + a ∈ B) := by
  have sub : A.image (· + a) ⊆ B := by
    intro y hy
    obtain ⟨x, hx, rfl⟩ := mem_image.mp hy
    exact step x hx
  have eq : (A.image (· + a)).card = A.card :=
    card_image_of_injective _ (fun _ _ h => add_right_cancel h)
  refine ⟨eq ▸ card_le_card sub, fun le x => ⟨step x, fun hx => ?_⟩⟩
  rw [← eq_of_subset_of_card_le sub (eq.symm ▸ le)] at hx
  obtain ⟨y, hy, h⟩ := mem_image.mp hx
  exact add_right_cancel h ▸ hy

/-- In a row of the two-by-two transition, the old endpoint selects
the row. The new endpoint selects the column. -/
private theorem grows (A B : Bool → Finset (ZMod (2*n)))
    (w : ℕ) (b : Bool) (d : Bool → ℕ) (hw : n.Coprime w)
    (nonempty : (A false).Nonempty)
    (step : ∀ i j, ∀ x ∈ A i, x + (↑(d i) + ↑(odd_join w b i j)) ∈ B j)
    (k : ℕ) (bound : ∀ i, k ≤ (A i).card) :
    ∃ j, min n (k+1) ≤ (B j).card := by
  by_contra! small
  have le (i j : Bool) : (B j).card ≤ (A i).card :=
    le_trans (Nat.le_of_lt_succ (lt_of_lt_of_le (small j) (min_le_right ..))) (bound i)
  have e (i j : Bool) := (shifted (step i j)).2 (le i j)
  have h₀ : odd_join w b false (!b) = w := by cases b <;> rfl
  have h₁ : odd_join w b true (!b) = 0 := by cases b <;> rfl
  have h₂ : odd_join w b true b = w := by cases b <;> rfl
  have h₃ : odd_join w b false b = 0 := by cases b <;> rfl
  have full : n ≤ (A false).card := by
    apply orbit _ _ hw nonempty
    intro x hx
    have hy : x + (d false : ZMod (2*n)) + w - d true ∈ A true := by
      rw [e true (!b), h₁, Nat.cast_zero, add_zero, sub_add_cancel, add_assoc, ← h₀]
      exact (e false (!b) x).mp hx
    have hz := (e true b _).mp hy
    rw [h₂] at hz
    rw [e false b, h₃, Nat.cast_zero, add_zero, two_mul (w : ZMod (2*n))]
    convert hz using 1
    abel
  have big := le_trans full (shifted (step false false)).1
  exact not_le.mpr (small false) (le_trans (min_le_left ..) big)

variable (w : ℕ → ℕ) (b : ℕ → Bool) (d : ℕ → Bool → ℕ)

private theorem append (x : ℕ → Bool) (m : ℕ) (r : Bool) :
    joined_length w b d x (m+1) r =
      joined_length w b d x m (x m) + (d m (x m) + odd_join (w (m+1)) (b (m+1)) (x m) r) := by
  simp only [joined_length, sum_range_succ, Nat.add_sub_cancel, Nat.succ_ne_zero, ite_false]
  omega

private theorem agree_prefix {x y : ℕ → Bool} (m : ℕ) (r : Bool) (eq : ∀ i < m, x i = y i) :
    joined_length w b d x m r = joined_length w b d y m r := by
  induction m generalizing r with
  | zero => simp [joined_length]
  | succ m ih =>
    rw [append, append, ih _ (fun i hi => eq i (by omega)), eq m (by omega)]

private noncomputable def reachable (n : ℕ) [NeZero (2*n)] (m : ℕ) (r : Bool) :
    Finset (ZMod (2*n)) := by
  classical
  exact univ.filter fun z => ∃ x, (joined_length w b d x m r : ZMod (2*n)) = z

variable [NeZero (2*n)]

private theorem holds (m : ℕ) (r : Bool) (z : ZMod (2*n)) :
    z ∈ reachable w b d n m r ↔ ∃ x, (joined_length w b d x m r : ZMod (2*n)) = z := by
  simp [reachable]

private theorem available (m : ℕ) (r : Bool) : (reachable w b d n m r).Nonempty :=
  ⟨_, (holds w b d m r _).mpr ⟨fun _ => false, rfl⟩⟩

private theorem extend (m : ℕ) (i j : Bool) :
    ∀ x ∈ reachable w b d n m i,
      x + (↑(d m i) + ↑(odd_join (w (m+1)) (b (m+1)) i j)) ∈ reachable w b d n (m+1) j := by
  intro z hz
  obtain ⟨x, rfl⟩ := (holds w b d m i _).mp hz
  refine (holds w b d (m+1) j _).mpr ⟨Function.update x m i, ?_⟩
  rw [append, Function.update_self, agree_prefix w b d m i (y := x), Nat.cast_add, Nat.cast_add]
  intro t ht
  exact Function.update_of_ne (ne_of_lt ht) i x

private theorem persists (m : ℕ) (i j : Bool) :
    (reachable w b d n m i).card ≤ (reachable w b d n (m+1) j).card :=
  (shifted (extend w b d m i j)).1


private theorem many (m : ℕ) (q : Finset ℕ)
    (mark : ∀ i ∈ q, 0 < i ∧ i < m ∧ n.Coprime (w i) ∧ i + 1 ∉ q)
    (r : Bool) :
    min n (q.card + 1) ≤ (reachable w b d n m r).card := by
  induction m using Nat.strong_induction_on generalizing q r with
  | h m ih =>
    cases m with
    | zero =>
      have empty : q = ∅ := eq_empty_of_forall_notMem fun i hi =>
        Nat.not_lt_zero _ (mark i hi).2.1
      rw [empty, card_empty, zero_add]
      exact le_trans (min_le_right ..) (card_pos.mpr (available w b d 0 r))
    | succ m =>
      by_cases h : m ∈ q
      · obtain ⟨pos, -, cop, -⟩ := mark _ h
        cases m with
        | zero => omega
        | succ k =>
          have good (i : ℕ) (hi : i ∈ q.erase (k+1)) :
              0 < i ∧ i < k ∧ n.Coprime (w i) ∧ i + 1 ∉ q.erase (k+1) := by
            obtain ⟨ne, mem⟩ := mem_erase.mp hi
            obtain ⟨p, l, c, a⟩ := mark i mem
            have neq : i ≠ k := fun he => a (he.symm ▸ h)
            exact ⟨p, by omega, c, fun ht => a (mem_erase.mp ht).2⟩
          have lower := ih k (by omega) _ good
          obtain ⟨j, big⟩ := grows _ _ _ _ _ cop (available w b d k false)
            (extend w b d k) _ lower
          rw [card_erase_of_mem h] at big
          have := card_pos.mpr (show q.Nonempty from ⟨_, h⟩)
          exact le_trans (by omega) (le_trans big (persists w b d (k+1) j r))
      · have good (i : ℕ) (hi : i ∈ q) :
            0 < i ∧ i < m ∧ n.Coprime (w i) ∧ i + 1 ∉ q := by
          obtain ⟨p, l, c, a⟩ := mark i hi
          have ne : i ≠ m := fun he => h (he ▸ hi)
          exact ⟨p, by omega, c, a⟩
        exact le_trans (ih m (by omega) q good false) (persists w b d m false r)

private theorem join_parity (a : ℕ) (ha : a % 2 = 1) (t i j : Bool) :
    odd_join a t i j % 2 = (t.toNat + i.toNat + j.toNat) % 2 := by
  cases t <;> cases i <;> cases j <;> simp [odd_join, ha]

private theorem parity (m : ℕ) (hw : ∀ i ≤ m, w i % 2 = 1)
    (hd : ∀ i < m, d i true % 2 = d i false % 2)
    (x y : ℕ → Bool) (r s : Bool) :
    (joined_length w b d x m r + r.toNat) % 2 =
      (joined_length w b d y m s + s.toNat) % 2 := by
  induction m generalizing r s with
  | zero =>
    simp only [joined_length, range_zero, sum_empty, zero_add, ↓reduceIte]
    have := join_parity _ (hw 0 (by decide)) (b 0) false r
    have := join_parity _ (hw 0 (by decide)) (b 0) false s
    omega
  | succ m ih =>
    rw [append, append]
    have := ih (fun i hi => hw i (by omega)) (fun i hi => hd i (by omega)) (x m) (y m)
    have := join_parity _ (hw (m+1) le_rfl) (b (m+1)) (x m) r
    have := join_parity _ (hw (m+1) le_rfl) (b (m+1)) (y m) s
    have : d m (x m) % 2 = d m (y m) % 2 := by
      cases x m <;> cases y m <;> simp [hd m (by omega)]
    omega

private theorem all_of_parity (S : Finset (ZMod (2*n))) (z : ZMod (2*n))
    (big : n ≤ S.card) (p : ∀ u ∈ S, u.val % 2 = z.val % 2) : z ∈ S := by
  classical
  have same (u : ZMod (2*n)) (hu : u ∈ insert z S) : u.val % 2 = z.val % 2 := by
    rcases mem_insert.mp hu with rfl | h
    · rfl
    · exact p _ h
  have bound : (insert z S).card ≤ (range n).card := by
    apply card_le_card_of_injOn (fun a => a.val / 2)
    · intro a _
      apply mem_range.mpr
      have := ZMod.val_lt a
      change a.val / 2 < n
      omega
    · intro a ha b hb e
      apply ZMod.val_injective
      have := same a ha
      have := same b hb
      change a.val / 2 = b.val / 2 at e
      omega
  by_contra notin
  rw [card_insert_of_notMem notin, card_range] at bound
  omega

end JoinResidues


open JoinResidues in
/-- Every residue of the prescribed parity modulo 2n occurs if there
are n−1 disjoint pairs of adjacent free positions with intervening
widths coprime to n. For a power of two any internal join is eligible,
so one may mark positions 1,3,...,2n−3. -/
theorem odd_joins_residues (n m t : ℕ) (w : ℕ → ℕ) (b : ℕ → Bool) (d : ℕ → Bool → ℕ)
    (r : Bool) (q : Finset ℕ) (hn : 0 < n) (hq : n ≤ q.card + 1)
    (mark : ∀ i ∈ q, 0 < i ∧ i < m ∧ n.Coprime (w i) ∧ i + 1 ∉ q)
    (hw : ∀ i ≤ m, w i % 2 = 1)
    (hd : ∀ i < m, d i true % 2 = d i false % 2)
    (ht : t % 2 = joined_length w b d (fun _ => false) m r % 2) :
    ∃ x, joined_length w b d x m r % (2*n) = t % (2*n) := by
  let : NeZero (2*n) := ⟨by omega⟩
  have big := many w b d m q mark r
  rw [min_eq_left hq] at big
  have p (z : ZMod (2*n)) (hz : z ∈ reachable w b d n m r) :
      z.val % 2 = (t : ZMod (2*n)).val % 2 := by
    obtain ⟨x, rfl⟩ := (holds w b d m r _).mp hz
    rw [ZMod.val_natCast, ZMod.val_natCast,
      Nat.mod_mod_of_dvd _ (dvd_mul_right 2 n), Nat.mod_mod_of_dvd _ (dvd_mul_right 2 n)]
    have := parity w b d m hw hd x (fun _ => false) r r
    omega
  obtain ⟨x, hx⟩ := (holds w b d m r _).mp (all_of_parity _ _ big p)
  exact ⟨x, (ZMod.natCast_eq_natCast_iff' _ _ _).mp hx⟩

end Erdos64
