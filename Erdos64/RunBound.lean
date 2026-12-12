module

public import Erdos64.ShoreSpectrum

@[expose] public section

/-!
# Simultaneous selection across a matching cut

A maximal interval of integers in the shore sumset can support only
one dyadic scale of witnesses. Within a product of two intervals there
are at most two ordered length pairs for the full cut.
-/

namespace Erdos64

namespace TwoCut

variable {V : Type} {G : SimpleGraph V} {b : V → Bool} {a₀ a₁ c₀ c₁ : V}
variable (T : TwoCut G b a₀ a₁ c₀ c₁)

include T in
/-- One fixed matching works for all cycles, including even ones. No
degree, finiteness or global cycle exclusion is needed for this test. -/
theorem escape (h : ∀ s ∈ sums G b a₀ a₁ c₀ c₁, ∀ k : ℕ, 2 ≤ k → s ≠ 2^k) :
    HasEscapingMatching G := by
  obtain ⟨f,M,hc⟩ := T.matching
  refine ⟨f,M,?_⟩
  intro n C hg
  have hgap := (hg.even_of_cut b hc).2.2
  obtain ⟨v,p,hp,hl,hcount⟩ := selectedSteps_exists_isCycle C M.inv
  have hc' := T.crosses_two M hc p
  have he := hcount.trans hg.2.2.1
  have hm := meets_cut M (b := b) (fun x y h => (hc x y h).mp) p (by omega)
  obtain ⟨s,hs,hs'⟩ := T.opening hp hm
  have hk : 2 ≤ Nat.log 2 n :=
    (Nat.le_log_iff_pow_le (by decide) (by have := hg.1; omega)).2 hg.1
  apply h s hs _ hk
  unfold dyadicGap at he hgap
  omega

end TwoCut

/-- The full integer segment from lo to i belongs to A. -/
def InRun (A : Set ℕ) (lo i : ℕ) : Prop := lo ≤ i ∧ ∀ t, lo ≤ t → t ≤ i → t ∈ A

namespace InRun

variable {A B S : Set ℕ} {a b i j k s : ℕ}

theorem plus (ha : InRun A a i) (hb : InRun B b j) :
    InRun (linkSums A B) (a+b) (i+j) := by
  have := ha.1
  have := hb.1
  refine ⟨by omega, ?_⟩
  intro t lo hi
  let u := max a (t-j)
  exact ⟨u, ha.2 _ (by unfold u; omega) (by unfold u; omega),
    t-u, hb.2 _ (by unfold u; omega) (by unfold u; omega), by unfold u; omega⟩

/-- For both selections, all scales reduce to the first two entries
of each consecutive run. The singleton selection needs the first. -/
theorem start (avoid : ∀ t ∈ S, ∀ e : ℕ, 2 ≤ e → t+2 ≠ 2^e)
    (hs : InRun S a s) (hk : 2 ≤ k) {d : ℕ} (hd : d ≤ 1) (he : s+d = 2^k) :
    s+d = a ∨ s+d = a+1 := by
  have := hs.1
  by_contra h
  exact avoid (s+d-2) (hs.2 _ (by omega) (by omega)) k hk (by omega)

theorem parity {u : ℕ} (hk : 2 ≤ k) (he : u = 2^k) : Even u :=
  he.symm ▸ (show Even 2 from ⟨1,rfl⟩).pow_of_ne_zero (by omega)

/-- The two offsets may use different cycles but the same run forces
their powers to agree, even if the exponents were chosen independently. -/
theorem one_power (avoid : ∀ t ∈ S, ∀ e : ℕ, 2 ≤ e → t+2 ≠ 2^e)
    (hi : InRun S a i) (hj : InRun S a j)
    {d f e : ℕ} (hd : d ≤ 1) (hf : f ≤ 1) (hk : 2 ≤ k) (he : 2 ≤ e)
    (h : i+d = 2^k) (h' : j+f = 2^e) : i+d = j+f := by
  have := start avoid hi hk hd h
  have := start avoid hj he hf h'
  obtain ⟨x,hx⟩ := parity hk h
  obtain ⟨y,hy⟩ := parity he h'
  omega

/-- This counts length pairs, not paths. It bounds the union over
*every* exponent even for unbounded spectra and arbitrary degrees. -/
theorem two_splits (avoid : ∀ t ∈ linkSums A B, ∀ e : ℕ, 2 ≤ e → t+2 ≠ 2^e)
    (hits : Finset (ℕ × ℕ))
    (hh : ∀ p ∈ hits, InRun A a p.1 ∧ InRun B b p.2 ∧
      ∃ e : ℕ, 2 ≤ e ∧ p.1 + p.2 = 2^e) : hits.card ≤ 2 := by
  have low (p : ℕ × ℕ) (hp : p ∈ hits) : a ≤ p.1 ∧ b ≤ p.2 ∧
      (p.1+p.2 = a+b ∨ p.1+p.2 = a+b+1) ∧ Even (p.1+p.2) := by
    obtain ⟨ha,hb,e,he,hs⟩ := hh p hp
    exact ⟨ha.1,hb.1,start avoid (ha.plus hb) he (Nat.zero_le 1) hs,parity he hs⟩
  by_cases h : Even (a+b)
  · apply le_trans _ (Finset.card_le_two (a := (a,b)) (b := (a,b)))
    apply Finset.card_le_card
    rintro ⟨u,v⟩ hp
    obtain ⟨hu,hv,he,x,hx⟩ := low _ hp
    obtain ⟨y,hy⟩ := h
    simp only [Finset.mem_insert, Finset.mem_singleton, Prod.mk.injEq]
    omega
  · apply le_trans _ (Finset.card_le_two (a := (a+1,b)) (b := (a,b+1)))
    apply Finset.card_le_card
    rintro ⟨u,v⟩ hp
    obtain ⟨hu,hv,he,heven⟩ := low _ hp
    have hne : u+v ≠ a+b := fun e => h (e ▸ (show Even (u+v) from heven))
    simp only [Finset.mem_insert, Finset.mem_singleton, Prod.mk.injEq]
    omega

end InRun

end Erdos64
