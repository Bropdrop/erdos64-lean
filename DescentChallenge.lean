module

public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Data.Int.ModEq

/-! Standalone Mathlib specifications of compatible detours and odd part descent. -/
@[expose] public section

namespace Erdos64
open Finset

section Arithmetic

variable {ι : Type*}

theorem dyadic_subset (S : Finset ι) (d w : ι → ℕ) (s : ℕ)
    (div : ∀ i ∈ S, 2 ^ w i ∣ d i) (heavy : 2 ^ s ≤ ∑ i ∈ S, 2 ^ w i) :
    ∃ T ⊆ S, T.Nonempty ∧ 2 ^ s ∣ ∑ i ∈ T, d i := by
  sorry

theorem full_residues (S : Finset ι) (d : ι → ℤ) (w : ι → ℕ) (n : ℕ)
    (val : ∀ i ∈ S, ∃ a : ℤ, d i = 2 ^ w i * (2*a+1))
    (total : (∑ i ∈ S, 2 ^ w i) + 1 = 2 ^ n) (t : ℤ) :
    ∃ T ⊆ S, (∑ i ∈ T, d i) ≡ t [ZMOD 2 ^ n] := by
  sorry

theorem half_residue (S : Finset ι) (d : ι → ℤ) (w : ι → ℕ) (s : ℕ)
    (val : ∀ i ∈ S, ∃ a : ℤ, d i = 2 ^ w i * (2*a+1))
    (small : ∀ i ∈ S, w i ≤ s) (heavy : 2^(s+1) - 1 ≤ ∑ i ∈ S, 2 ^ w i) :
    ∃ T ⊆ S, (∑ i ∈ T, 2 ^ w i : ℕ) < 2^(s+1) ∧
      (∑ i ∈ T, d i) ≡ 2 ^ s [ZMOD 2 ^ (s+1)] := by
  sorry

end Arithmetic

def HasDyadicCycle {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ (k : ℕ) (v : V) (p : G.Walk v v), 2 ≤ k ∧ p.IsCycle ∧ p.length = 2^k

structure DetourRing {V : Type} (G : SimpleGraph V) (n : ℕ) where
  start : ℕ → V
  tag : V → ℕ

namespace DetourRing
variable {V : Type} {G : SimpleGraph V} {n : ℕ} (D : DetourRing G n)

def arc (i l : ℕ) : Prop :=
  ∃ p : G.Walk (D.start i) (D.start ((i+1)%n)), p.IsPath ∧ p.length = l ∧
    0 < l ∧ ∀ j < l, D.tag (p.getVert j) = i

theorem choose_arcs (a b : ℕ → ℕ) (paths : ∀ i < n, D.arc i (a i) ∧ D.arc i (b i))
    (big : 3 ≤ ∑ i ∈ range n, min (a i) (b i)) (T : Finset ℕ) :
    ∃ (x : V) (p : G.Walk x x), p.IsCycle ∧
      p.length = ∑ i ∈ range n, if i ∈ T then b i else a i := by
  sorry

theorem descend (a b w : ℕ → ℕ) (S : Finset ℕ) (s m : ℕ)
    (paths : ∀ i < n, D.arc i (a i) ∧ D.arc i (b i))
    (big : 3 ≤ ∑ i ∈ range n, min (a i) (b i))
    (base : ∑ i ∈ range n, a i = 2^s * m)
    (sub : S ⊆ range n) (short : ∀ i ∈ S, b i < a i)
    (div : ∀ i ∈ S, 2 ^ w i ∣ a i - b i) (heavy : 2^s ≤ ∑ i ∈ S, 2 ^ w i) :
    ∃ (q : ℕ) (x : V) (p : G.Walk x x), 0 < q ∧ q < m ∧ p.IsCycle ∧ p.length = 2^s * q := by
  sorry

theorem three (a b w : ℕ → ℕ) (S : Finset ℕ) (s : ℕ)
    (paths : ∀ i < n, D.arc i (a i) ∧ D.arc i (b i))
    (big : 3 ≤ ∑ i ∈ range n, min (a i) (b i))
    (base : ∑ i ∈ range n, a i = 2^s * 3)
    (sub : S ⊆ range n) (short : ∀ i ∈ S, b i < a i)
    (div : ∀ i ∈ S, 2 ^ w i ∣ a i - b i) (heavy : 2^s ≤ ∑ i ∈ S, 2 ^ w i) :
    HasDyadicCycle G := by
  sorry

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
  sorry

theorem three_or_double (a b w : ℕ → ℕ) (S : Finset ℕ) (s : ℕ)
    (paths : ∀ i < n, D.arc i (a i) ∧ D.arc i (b i))
    (big : 3 ≤ ∑ i ∈ range n, min (a i) (b i))
    (base : ∑ i ∈ range n, a i = 2^s * 3)
    (sub : S ⊆ range n)
    (val : ∀ i ∈ S, ∃ z : ℤ, (b i : ℤ) - a i = 2 ^ w i * (2*z+1))
    (small : ∀ i ∈ S, w i ≤ s) (heavy : 2^(s+1) - 1 ≤ ∑ i ∈ S, 2 ^ w i)
    (gain : ∀ i ∈ S, b i ≤ a i + 3 * 2 ^ w i) :
    HasDyadicCycle G ∨ ∃ (x : V) (p : G.Walk x x), p.IsCycle ∧ p.length = 2^(s+1)*3 := by
  sorry

theorem force (a b w : ℕ → ℕ) (S : Finset ℕ) (s : ℕ)
    (paths : ∀ i < n, D.arc i (a i) ∧ D.arc i (b i))
    (big : 3 ≤ ∑ i ∈ range n, min (a i) (b i))
    (upper : ∑ i ∈ range n, max (a i) (b i) < 2^s * 3)
    (sub : S ⊆ range n)
    (val : ∀ i ∈ S, ∃ z : ℤ, (b i : ℤ) - a i = 2 ^ w i * (2*z+1))
    (total : (∑ i ∈ S, 2 ^ w i : ℕ) + 1 = 2^s) :
    HasDyadicCycle G := by
  sorry

end DetourRing
end Erdos64
