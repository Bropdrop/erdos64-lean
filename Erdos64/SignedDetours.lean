module

public import Erdos64.OddDescent
public import Erdos64.HalfResidue

/-!
# Signed changes of arc lengths

An increment of exact dyadic weight 2^j is 2^j times an odd integer,
of either sign. A suitable subset raises the guaranteed power dividing
the length. The size of the subset is controlled in the same weights.
-/

@[expose] public section

namespace Erdos64.DetourRing
open Finset
variable {V : Type} {G : SimpleGraph V} {n : ℕ} (D : DetourRing G n)

private theorem replacement_sum (a b : ℕ → ℕ) (T : Finset ℕ) (ht : T ⊆ range n) :
    ((∑ i ∈ range n, if i ∈ T then b i else a i : ℕ) : ℤ) =
      ((∑ i ∈ range n, a i : ℕ) : ℤ) + ∑ i ∈ T, ((b i : ℤ) - a i) := by
  have e : (∑ i ∈ range n, if i ∈ T then (b i : ℤ) - a i else 0) =
      ∑ i ∈ T, ((b i : ℤ) - a i) := by
    rw [sum_ite_mem, inter_eq_right.mpr ht]
  rw [← e, Nat.cast_sum, Nat.cast_sum, ← sum_add_distrib]
  exact sum_congr rfl fun i _ => by split <;> omega

private theorem next_power {s m l : ℕ} (odd : Odd m) (z : ℤ)
    (len : (l : ℤ) = ((2^s * m : ℕ) : ℤ) + z)
    (residue : z ≡ 2 ^ s [ZMOD 2 ^ (s+1)]) : 2^(s+1) ∣ l := by
  apply Int.natCast_dvd_natCast.mp
  rw [len, Nat.cast_pow, Nat.cast_ofNat]
  apply (residue.add_left _).dvd_iff.mpr
  obtain ⟨j,hj⟩ := odd
  refine ⟨(j : ℤ)+1,?_⟩
  rw [hj]
  push_cast
  rw [pow_succ]
  ring

/-- The selected signed changes have total weight below the new modulus.
There is no assumption on the total size of all of the alternative arcs. -/
theorem raise_power (a b w : ℕ → ℕ) (S : Finset ℕ) (s m : ℕ)
    (paths : ∀ i < n, D.arc i (a i) ∧ D.arc i (b i))
    (big : 3 ≤ ∑ i ∈ range n, min (a i) (b i))
    (base : ∑ i ∈ range n, a i = 2^s * m) (odd : Odd m)
    (sub : S ⊆ range n)
    (val : ∀ i ∈ S, ∃ z : ℤ, (b i : ℤ) - a i = 2 ^ w i * (2*z+1))
    (small : ∀ i ∈ S, w i ≤ s) (heavy : 2^(s+1) - 1 ≤ ∑ i ∈ S, 2 ^ w i) :
    ∃ T ⊆ S, (∑ i ∈ T, 2 ^ w i : ℕ) < 2^(s+1) ∧
      ∃ (x : V) (p : G.Walk x x), p.IsCycle ∧ 2^(s+1) ∣ p.length ∧
        (p.length : ℤ) = ((2^s * m : ℕ) : ℤ) + ∑ i ∈ T, ((b i : ℤ) - a i) := by
  obtain ⟨T,st,light,res⟩ := half_residue S (fun i => (b i : ℤ) - a i) w s val small heavy
  obtain ⟨x,p,cyc,len⟩ := D.choose_arcs a b paths big T
  have eq := replacement_sum a b T (st.trans sub)
  rw [← len, base] at eq
  exact ⟨T,st,light,x,p,cyc,next_power odd _ eq res,eq⟩

/-- For baseline 3M and gains at most three times their weight, either
the cycle becomes dyadic or the same odd part occurs at twice the length. -/
theorem three_or_double (a b w : ℕ → ℕ) (S : Finset ℕ) (s : ℕ)
    (paths : ∀ i < n, D.arc i (a i) ∧ D.arc i (b i))
    (big : 3 ≤ ∑ i ∈ range n, min (a i) (b i))
    (base : ∑ i ∈ range n, a i = 2^s * 3)
    (sub : S ⊆ range n)
    (val : ∀ i ∈ S, ∃ z : ℤ, (b i : ℤ) - a i = 2 ^ w i * (2*z+1))
    (small : ∀ i ∈ S, w i ≤ s) (heavy : 2^(s+1) - 1 ≤ ∑ i ∈ S, 2 ^ w i)
    (gain : ∀ i ∈ S, b i ≤ a i + 3 * 2 ^ w i) :
    HasDyadicCycle G ∨ ∃ (x : V) (p : G.Walk x x), p.IsCycle ∧ p.length = 2^(s+1)*3 := by
  obtain ⟨T,st,light,x,p,cyc,⟨q,eq⟩,len⟩ :=
    D.raise_power a b w S s 3 paths big base (by decide) sub val small heavy
  have upper : (∑ i ∈ T, ((b i : ℤ) - a i)) ≤ ((3 * ∑ i ∈ T, 2 ^ w i : ℕ) : ℤ) := by
    rw [mul_sum, Nat.cast_sum]
    apply sum_le_sum
    intro i hi
    have := gain i (st hi)
    omega
  have pos := cyc.three_le_length
  have nq : 0 < q := by
    by_contra! low
    rw [show q = 0 by omega, mul_zero] at eq
    omega
  have bound : q < 5 := by
    apply Nat.lt_of_mul_lt_mul_left (a := 2^(s+1))
    rw [← eq]
    rw [pow_succ] at light ⊢
    omega
  by_cases low : q < 3
  · exact Or.inl (dyadic_of_small_factor cyc eq nq low)
  rcases (show q = 3 ∨ q = 4 by omega) with rfl|rfl
  · exact Or.inr ⟨x,p,cyc,eq⟩
  · exact Or.inl ⟨s+1+2,x,p,by omega,cyc,by rw [pow_add]; exact eq⟩


/-- Cover one full residue system of changes with an arbitrary initial
length. Below three times the modulus every positive multiple is dyadic. -/
theorem force (a b w : ℕ → ℕ) (S : Finset ℕ) (s : ℕ)
    (paths : ∀ i < n, D.arc i (a i) ∧ D.arc i (b i))
    (big : 3 ≤ ∑ i ∈ range n, min (a i) (b i))
    (upper : ∑ i ∈ range n, max (a i) (b i) < 2^s * 3)
    (sub : S ⊆ range n)
    (val : ∀ i ∈ S, ∃ z : ℤ, (b i : ℤ) - a i = 2 ^ w i * (2*z+1))
    (total : (∑ i ∈ S, 2 ^ w i : ℕ) + 1 = 2^s) :
    HasDyadicCycle G := by
  obtain ⟨T,st,res⟩ := full_residues S (fun i => (b i : ℤ) - a i) w s val total
    (-((∑ i ∈ range n, a i : ℕ) : ℤ))
  obtain ⟨x,p,cyc,len⟩ := D.choose_arcs a b paths big T
  have low := cyc.three_le_length
  have hi : p.length < 2^s * 3 := by
    rw [len]
    exact lt_of_le_of_lt (sum_le_sum fun i _ => by split <;> omega) upper
  have dv : 2 ^ s ∣ p.length := by
    apply Int.natCast_dvd_natCast.mp
    rw [len, replacement_sum a b T (st.trans sub), Nat.cast_pow, Nat.cast_ofNat]
    apply (res.add_left _).dvd_iff.mpr
    rw [add_neg_cancel]
    exact dvd_zero _
  obtain ⟨q,e⟩ := dv
  apply dyadic_of_small_factor cyc e _ (Nat.lt_of_mul_lt_mul_left (e ▸ hi))
  by_contra! small
  rw [show q = 0 by omega, mul_zero] at e
  omega

end Erdos64.DetourRing
