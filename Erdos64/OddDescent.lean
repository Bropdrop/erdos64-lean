module

public import Erdos64.DetourRing
public import Erdos64.DyadicSubset
public import Erdos64.TerminalOpening

/-!
# Decreasing the odd part by changing a simple cycle

Start at length 2^s * m. If the available shortenings have total
dyadic weight at least 2^s, their sum can be made a positive multiple
of 2^s. The new simple cycle then has odd part strictly below m.
-/

@[expose] public section

namespace Erdos64
open Finset

variable {V : Type} {G : SimpleGraph V}

/-- The factor after removing a specified power of two need not be odd.
If it is one or two, the cycle itself has dyadic length. -/
theorem dyadic_of_small_factor {x : V} {p : G.Walk x x} (cycle : p.IsCycle)
    {s q : ℕ} (len : p.length = 2^s * q) (pos : 0 < q) (small : q < 3) :
    HasDyadicCycle G := by
  have aux (k : ℕ) (e : p.length = 2^k) : HasDyadicCycle G := by
    refine ⟨k,x,p,?_,cycle,e⟩
    have h := cycle.three_le_length
    by_contra! low
    have : 2^k ≤ (2:ℕ)^1 := Nat.pow_le_pow_right (by decide) (by omega)
    omega
  rcases (show q = 1 ∨ q = 2 by omega) with rfl|rfl
  · exact aux s (by simpa using len)
  · exact aux (s+1) (by rw [pow_succ]; exact len)

namespace DetourRing
variable {n : ℕ} (D : DetourRing G n)

/-- Only the arcs in S need a strict shortening. All successive replacements
use one common labeling, allowing them to meet at consecutive junctions. -/
theorem descend (a b w : ℕ → ℕ) (S : Finset ℕ) (s m : ℕ)
    (paths : ∀ i < n, D.arc i (a i) ∧ D.arc i (b i))
    (big : 3 ≤ ∑ i ∈ range n, min (a i) (b i))
    (base : ∑ i ∈ range n, a i = 2^s * m)
    (sub : S ⊆ range n) (short : ∀ i ∈ S, b i < a i)
    (div : ∀ i ∈ S, 2 ^ w i ∣ a i - b i) (heavy : 2^s ≤ ∑ i ∈ S, 2 ^ w i) :
    ∃ (q : ℕ) (x : V) (p : G.Walk x x), 0 < q ∧ q < m ∧ p.IsCycle ∧ p.length = 2^s * q := by
  obtain ⟨T,st,ne,dv⟩ := dyadic_subset S (fun i => a i - b i) w s div heavy
  have lower : 0 < ∑ i ∈ T, (a i - b i) :=
    sum_pos (fun i hi => Nat.sub_pos_of_lt (short i (st hi))) ne
  obtain ⟨x,p,cyc,len⟩ := D.choose_arcs a b paths big T
  have part : p.length + (∑ i ∈ T, (a i - b i)) = 2^s * m := by
    rw [len, ← base]
    have e : (∑ i ∈ range n, if i ∈ T then a i - b i else 0) =
        ∑ i ∈ T, (a i - b i) := by
      rw [sum_ite_mem, inter_eq_right.mpr (st.trans sub)]
    rw [← e, ← sum_add_distrib]
    refine sum_congr rfl fun i _ => ?_
    by_cases hi : i ∈ T
    · simp only [ite_eq_left hi, Nat.add_sub_of_le (short i (st hi)).le]
    · simp [hi]
  have dp : 2^s ∣ p.length := by
    have h := Nat.dvd_sub (dvd_mul_right (2^s) m) dv
    rwa [← part, Nat.add_sub_cancel] at h
  obtain ⟨q,hq⟩ := dp
  refine ⟨q,x,p,?_,?_,cyc,hq⟩
  · have h := cyc.three_le_length
    by_contra! low
    rw [show q = 0 by omega, mul_zero] at hq
    omega
  · exact Nat.lt_of_mul_lt_mul_left (by rw [← hq]; omega : 2^s*q < 2^s*m)

/-- In particular a cycle of length three times a power of two admits
no such family of shortenings in a dyadic-free graph. -/
theorem three (a b w : ℕ → ℕ) (S : Finset ℕ) (s : ℕ)
    (paths : ∀ i < n, D.arc i (a i) ∧ D.arc i (b i))
    (big : 3 ≤ ∑ i ∈ range n, min (a i) (b i))
    (base : ∑ i ∈ range n, a i = 2^s * 3)
    (sub : S ⊆ range n) (short : ∀ i ∈ S, b i < a i)
    (div : ∀ i ∈ S, 2 ^ w i ∣ a i - b i) (heavy : 2^s ≤ ∑ i ∈ S, 2 ^ w i) :
    HasDyadicCycle G := by
  obtain ⟨q,x,p,hq,lt,cyc,len⟩ := D.descend a b w S s 3 paths big base sub short div heavy
  exact dyadic_of_small_factor cyc len hq lt

end DetourRing
end Erdos64
