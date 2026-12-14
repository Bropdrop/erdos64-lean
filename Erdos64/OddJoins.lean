module

public import Mathlib.Data.Nat.Basic

/-!
# Six arc choices with odd joins

Fix the two central choices. Each outside pair of choices supplies
two lengths a step of two apart modulo eight. Together these supply
three residues of the right parity. The fourth cannot stay missing
when we vary the central choices, because of the odd middle join.
-/

@[expose] public section
namespace Erdos64

namespace OddJoins

/-- A two-by-two array of the same parity with nonzero mixed difference
modulo four contains two entries a step of two apart modulo eight. -/
private theorem step (f : Bool → Bool → ℕ)
    (par : ∀ x y, f x y % 2 = f false false % 2)
    (mixed : (f false false + f true true) % 4 ≠ (f false true + f true false) % 4) :
    ∃ x y u v, f u v % 8 = (f x y + 2) % 8 := by
  have h : ∃ u v, f u v % 4 ≠ f false false % 4 := by
    apply Classical.byContradiction
    intro none
    have H (u v : Bool) : f u v % 4 = f false false % 4 :=
      Classical.byContradiction fun h => none ⟨u, v, h⟩
    have := H false true
    have := H true false
    have := H true true
    omega
  obtain ⟨u, v, ne⟩ := h
  have := par u v
  by_cases e : f u v % 8 = (f false false + 2) % 8
  · exact ⟨false, false, u, v, e⟩
  · exact ⟨u, v, false, false, by omega⟩

private theorem missing (a a' b b' c t : ℕ)
    (ha : a' % 8 = (a + 2) % 8) (hb : b' % 8 = (b + 2) % 8)
    (par : (a + b + c) % 2 = t % 2)
    (h₀ : (a + b + c) % 8 ≠ t % 8) (h₁ : (a' + b + c) % 8 ≠ t % 8)
    (h₂ : (a' + b' + c) % 8 ≠ t % 8) :
    (a + b + c) % 8 = (t + 2) % 8 := by
  omega

private theorem rectangle (f g : Bool → Bool → Bool → ℕ) (c : Bool → Bool → ℕ) (t : ℕ)
    (F : ∀ i, ∃ x y u v, f i u v % 8 = (f i x y + 2) % 8)
    (G : ∀ j, ∃ x y u v, g j u v % 8 = (g j x y + 2) % 8)
    (par : ∀ i j x y z w, (f i x y + g j z w + c i j) % 2 = t % 2)
    (mixed : (c false false + c true true) % 4 ≠ (c false true + c true false) % 4) :
    ∃ i j x y z w, (f i x y + g j z w + c i j) % 8 = t % 8 := by
  apply Classical.byContradiction
  intro none
  have no (i j x y z w : Bool) : (f i x y + g j z w + c i j) % 8 ≠ t % 8 :=
    fun e => none ⟨i, j, x, y, z, w, e⟩
  have miss {i j x y u v z w r s : Bool}
      (hf : f i u v % 8 = (f i x y + 2) % 8)
      (hg : g j r s % 8 = (g j z w + 2) % 8) :
      (f i x y + g j z w + c i j) % 8 = (t + 2) % 8 :=
    missing _ _ _ _ _ _ hf hg (par ..) (no i j x y z w) (no i j u v z w) (no i j u v r s)
  obtain ⟨_, _, _, _, hf⟩ := F false
  obtain ⟨_, _, _, _, hf'⟩ := F true
  obtain ⟨_, _, _, _, hg⟩ := G false
  obtain ⟨_, _, _, _, hg'⟩ := G true
  have := miss hf hg
  have := miss hf hg'
  have := miss hf' hg
  have := miss hf' hg'
  omega

end OddJoins

/-- A path of width `a` is traversed iff the endpoints differ.
The bit `b` encodes which ends agree before switching either arc. -/
def odd_join (a : ℕ) (b x y : Bool) : ℕ :=
  if b ^^ x ^^ y then a else 0

namespace OddJoins

private theorem join_par (a : ℕ) (ha : a % 2 = 1) (b x y : Bool) :
    odd_join a b x y % 2 = (b.toNat + x.toNat + y.toNat) % 2 := by
  cases b <;> cases x <;> cases y <;> simp [odd_join, ha]

private theorem mixed_join (a : ℕ) (ha : a % 2 = 1) (b : Bool) :
    (odd_join a b false false + odd_join a b true true) % 4 ≠
    (odd_join a b false true + odd_join a b true false) % 4 := by
  cases b <;> simp [odd_join] <;> omega

/-- Number an outside pair of switches toward the middle, and fix
the adjacent central switch to `i`. -/
private def side (a b c : ℕ) (p q r : Bool) (d e : Bool → ℕ) (i x y : Bool) :=
  d x + e y + odd_join a p false x + odd_join b q x y + odd_join c r y i

private theorem side_par {a b c : ℕ} (ha : a % 2 = 1) (hb : b % 2 = 1)
    (hc : c % 2 = 1) (p q r : Bool) {d e : Bool → ℕ}
    (hd : d true % 2 = d false % 2) (he : e true % 2 = e false % 2)
    (i x y : Bool) :
    side a b c p q r d e i x y % 2 =
      (d false + e false + p.toNat + q.toNat + r.toNat + i.toNat) % 2 := by
  have hx : d x % 2 = d false % 2 := by cases x <;> simp [hd]
  have hy : e y % 2 = e false % 2 := by cases y <;> simp [he]
  have h := join_par a ha p false x
  have := join_par b hb q x y
  have := join_par c hc r y i
  simp only [Bool.toNat_false, Nat.add_zero] at h
  unfold side
  omega

private theorem side_step {a b c : ℕ} (ha : a % 2 = 1) (hb : b % 2 = 1)
    (hc : c % 2 = 1) (p q r : Bool) {d e : Bool → ℕ}
    (hd : d true % 2 = d false % 2) (he : e true % 2 = e false % 2)
    (i : Bool) :
    ∃ x y u v, side a b c p q r d e i u v % 8 = (side a b c p q r d e i x y + 2) % 8 := by
  apply step
  · intro x y
    rw [side_par ha hb hc p q r hd he, side_par ha hb hc p q r hd he]
  · have := mixed_join b hb q
    unfold side
    omega
end OddJoins

open OddJoins in
/-- Six consecutive free binary arc choices realize every residue of
the compatible parity modulo eight. Each pair of alternative arcs
has the same parity, as happens on an even face after removing two
odd-width contacts. Boundary choices are absorbed into `b₀,b₆`. -/
theorem odd_joins_six
    (a₀ a₁ a₂ a₃ a₄ a₅ a₆ : ℕ) (b₀ b₁ b₂ b₃ b₄ b₅ b₆ : Bool)
    (d₁ d₂ d₃ d₄ d₅ d₆ : Bool → ℕ) (t : ℕ)
    (w₀ : a₀ % 2 = 1) (w₁ : a₁ % 2 = 1) (w₂ : a₂ % 2 = 1) (w₃ : a₃ % 2 = 1)
    (w₄ : a₄ % 2 = 1) (w₅ : a₅ % 2 = 1) (w₆ : a₆ % 2 = 1)
    (h₁ : d₁ true % 2 = d₁ false % 2) (h₂ : d₂ true % 2 = d₂ false % 2)
    (h₃ : d₃ true % 2 = d₃ false % 2) (h₄ : d₄ true % 2 = d₄ false % 2)
    (h₅ : d₅ true % 2 = d₅ false % 2) (h₆ : d₆ true % 2 = d₆ false % 2)
    (parity : t % 2 = (d₁ false + d₂ false + d₃ false + d₄ false + d₅ false + d₆ false +
      b₀.toNat + b₁.toNat + b₂.toNat + b₃.toNat + b₄.toNat + b₅.toNat + b₆.toNat) % 2) :
    ∃ x₁ x₂ x₃ x₄ x₅ x₆,
      (d₁ x₁ + d₂ x₂ + d₃ x₃ + d₄ x₄ + d₅ x₅ + d₆ x₆ +
       odd_join a₀ b₀ false x₁ + odd_join a₁ b₁ x₁ x₂ + odd_join a₂ b₂ x₂ x₃ +
       odd_join a₃ b₃ x₃ x₄ + odd_join a₄ b₄ x₄ x₅ + odd_join a₅ b₅ x₅ x₆ +
       odd_join a₆ b₆ x₆ false) % 8 = t % 8 := by
  let f := side a₀ a₁ a₂ b₀ b₁ b₂ d₁ d₂
  let g := side a₆ a₅ a₄ b₆ b₅ b₄ d₆ d₅
  let c := fun i j => d₃ i + d₄ j + odd_join a₃ b₃ i j
  have par (i j x y z w : Bool) : (f i x y + g j z w + c i j) % 2 = t % 2 := by
    have hi : d₃ i % 2 = d₃ false % 2 := by cases i <;> simp [h₃]
    have hj : d₄ j % 2 = d₄ false % 2 := by cases j <;> simp [h₄]
    have := side_par w₀ w₁ w₂ b₀ b₁ b₂ h₁ h₂ i x y
    have := side_par w₆ w₅ w₄ b₆ b₅ b₄ h₆ h₅ j z w
    have := join_par a₃ w₃ b₃ i j
    dsimp only [f, g, c]
    omega
  have mixed : (c false false + c true true) % 4 ≠ (c false true + c true false) % 4 := by
    have := mixed_join a₃ w₃ b₃
    dsimp only [c]
    omega
  obtain ⟨i, j, x, y, z, w, e⟩ := rectangle f g c t
    (side_step w₀ w₁ w₂ b₀ b₁ b₂ h₁ h₂) (side_step w₆ w₅ w₄ b₆ b₅ b₄ h₆ h₅) par mixed
  have symm (a : ℕ) (b u v : Bool) : odd_join a b u v = odd_join a b v u := by
    cases u <;> cases v <;> simp [odd_join]
  refine ⟨x, y, i, j, w, z, ?_⟩
  rw [symm a₄, symm a₅, symm a₆]
  dsimp only [f, g, c, side] at e
  omega

end Erdos64
