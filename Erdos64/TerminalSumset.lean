module

public import Erdos64.TerminalSeries
public import Mathlib.Data.Int.Interval
public import Mathlib.Data.Finset.Max
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Ring.Periodic
import Mathlib.Tactic.Push

/-!
# Runs of consecutive sums and simple cycle lengths

Each region may offer a different finite spectrum. A gcd restriction on
differences allows one extra point of a translated interval to be reached
per region, until the whole interval is covered. From then on each new
spectrum extends the interval by at least one. The closing path in the
graph theorem is fixed throughout, even if it consists of a single edge.
-/

@[expose] public section
namespace Erdos64
open Finset Function

/-- For a periodic predicate on the integers, the least positive period divides
every period. The remainder is itself a period by subtraction. -/
private theorem least_period (P : ℤ → Prop) {u : ℤ} (hu : 0 < u)
    (per : Periodic P u) :
    ∃ d : ℤ, Periodic P d ∧ ∀ z : ℤ, Periodic P z → d ∣ z := by
  classical
  have exists_period : ∃ d : ℕ, 0 < d ∧ Periodic P (d : ℤ) :=
    ⟨u.toNat, by omega, by rwa [Int.toNat_of_nonneg hu.le]⟩
  let d : ℤ := Nat.find exists_period
  have spec := Nat.find_spec exists_period
  have hd : 0 < d := by unfold d; omega
  have hp : Periodic P d := spec.2
  refine ⟨d, hp, fun z hz => Int.dvd_of_emod_eq_zero ?_⟩
  have hrem : Periodic P (z % d) := by
    rw [Int.emod_def, mul_comm]
    exact hz.sub_period (hp.int_mul (z / d))
  have lo := Int.emod_nonneg z hd.ne'
  have hi := Int.emod_lt_of_pos z hd
  by_contra ne
  have := Nat.find_min' exists_period (m := (z % d).toNat)
    ⟨by omega, by rwa [Int.toNat_of_nonneg lo]⟩
  unfold d at *
  omega

/-- A subset of a window closed under allowed differences contains every point
whose residue modulo the common stride has a representative in the subset. -/
private theorem window_closed (A S : Finset ℤ) (b g : ℤ) (ha : A.Nonempty)
    (diam : ∀ x ∈ A, ∀ y ∈ A, x - y ≤ b)
    (span : ∀ d : ℤ, (∀ x ∈ A, ∀ y ∈ A, d ∣ x - y) → d ∣ g)
    (hg : g ≠ 0)
    (reps : ∀ x ∈ Ico 0 b, ∃ y ∈ S, y ∈ Ico 0 b ∧ g ∣ x - y)
    (closed : ∀ y ∈ S, ∀ a ∈ A, ∀ c ∈ A, y + (a - c) ∈ Ico 0 b → y + (a - c) ∈ S) :
    Ico 0 b ⊆ S := by
  let l := A.min' ha
  let h := A.max' ha
  have hl : l ∈ A := A.min'_mem ha
  have hh : h ∈ A := A.max'_mem ha
  have bounds : ∀ a ∈ A, l ≤ a ∧ a ≤ h :=
    fun a am => ⟨A.min'_le a am, A.le_max' a am⟩
  let u := h - l
  have hub : u ≤ b := diam h hh l hl
  have hu : 0 < u := by
    by_contra hn
    have dvd := span 0 (by
      intro a am c cm
      have := bounds a am
      have := bounds c cm
      have eq : a - c = 0 := by unfold u at hn; omega
      rw [eq])
    exact hg (zero_dvd_iff.mp dvd)
  have move : ∀ x ∈ Ico 0 b, ∀ y ∈ Ico 0 b, ∀ a ∈ A, ∀ c ∈ A,
      x = y + (a - c) → (x ∈ S ↔ y ∈ S) := by
    intro x hx y hy a ha c hc eq
    constructor
    · intro xm
      have e : x + (c - a) = y := by omega
      simpa only [e] using closed x xm c hc a ha (by rw [e]; exact hy)
    · intro ym
      rw [eq] at hx ⊢
      exact closed y ym a ha c hc hx
  let P : ℤ → Prop := fun z => z % u ∈ S
  have related : ∀ a ∈ A, Periodic P (a - l) := by
    intro a am z
    have ab := bounds a am
    have xlo := Int.emod_nonneg z hu.ne'
    have xhi := Int.emod_lt_of_pos z hu
    have xin : z % u ∈ Ico 0 b := mem_Ico.mpr ⟨xlo, by omega⟩
    apply propext
    unfold P
    rw [← Int.emod_add_emod]
    by_cases small : z % u + (a - l) < u
    · rw [Int.emod_eq_of_lt (by omega) small]
      exact move _ (mem_Ico.mpr ⟨by omega, by omega⟩) _ xin a am l hl rfl
    · have hi : z % u + (a - l) - u < u := by unfold u at *; omega
      have lo : 0 ≤ z % u + (a - l) - u := by omega
      rw [← Int.sub_emod_right, Int.emod_eq_of_lt lo hi]
      exact move _ (mem_Ico.mpr ⟨lo, by omega⟩) _ xin a am h hh (by unfold u; omega)
  obtain ⟨d, hd, divides⟩ := least_period P hu (related h hh)
  have dg := span d (by
    intro a am c cm
    exact divides _ (by
      rw [show a - c = (a - l) - (c - l) by omega]
      exact (related a am).sub_period (related c cm)))
  have wrap : ∀ n : ℕ, (n : ℤ) < b → (P n ↔ (n : ℤ) ∈ S) := by
    intro n
    induction n using Nat.strong_induction_on with
    | h n ih =>
      intro nb
      by_cases small : (n : ℤ) < u
      · simp only [P, Int.emod_eq_of_lt (Int.natCast_nonneg n) small]
      let t := ((n : ℤ) - u).toNat
      have et : (t : ℤ) = (n : ℤ) - u := by unfold t; omega
      have eq : P n = P t := by
        rw [et, (related h hh).sub_eq]
      rw [eq, ih t (by omega) (by omega)]
      exact move _ (mem_Ico.mpr ⟨by omega, by omega⟩) _ (mem_Ico.mpr ⟨by omega, nb⟩)
        l hl h hh (by unfold u at et; omega)
  have iff : ∀ z ∈ Ico 0 b, P z ↔ z ∈ S := by
    intro z zm
    obtain ⟨zl, zh⟩ := mem_Ico.mp zm
    simpa only [Int.toNat_of_nonneg zl] using wrap z.toNat (by omega)
  intro x xm
  obtain ⟨y, ys, ym, hxy⟩ := reps x xm
  obtain ⟨k, eq⟩ := dvd_trans dg hxy
  apply (iff x xm).mp
  have ex : x = y + k * d := by rw [mul_comm]; omega
  have period : P (y + k * d) = P y := by simpa using hd.int_mul k y
  rw [ex, period]
  exact (iff y ym).mpr ys

private theorem extend_choice (A : ℕ → Finset ℤ) (n : ℕ) (f : ℕ → ℤ)
    (hf : ∀ i < n, f i ∈ A i) (w : ℤ) (hw : w ∈ A n) :
    ∃ t : ℕ → ℤ, (∀ i < n + 1, t i ∈ A i) ∧
      (∑ i ∈ range (n + 1), t i) = (∑ i ∈ range n, f i) + w := by
  refine ⟨update f n w, ?_, ?_⟩
  · intro i hi
    by_cases e : i = n
    · simpa [e] using hw
    · rw [update_of_ne e]
      exact hf i (by omega)
  · rw [sum_range_succ, update_self]
    congr 1
    exact sum_congr rfl (fun i hi => update_of_ne (mem_range.mp hi).ne w f)

private theorem grow_window (A S : Finset ℤ) (b : ℕ) (g : ℤ)
    (ha : A.Nonempty) (diam : ∀ x ∈ A, ∀ y ∈ A, x - y ≤ (b : ℤ))
    (span : ∀ d : ℤ, (∀ x ∈ A, ∀ y ∈ A, d ∣ x - y) → d ∣ g)
    (hg : g ≠ 0)
    (reps : ∀ x ∈ Ico 0 (b : ℤ), ∃ y ∈ S, y ∈ Ico 0 (b : ℤ) ∧ g ∣ x - y)
    (inside : S ⊆ Ico 0 (b : ℤ)) :
    ∃ (w : ℤ) (T : Finset ℤ), S ⊆ T ∧ T ⊆ Ico 0 (b : ℤ) ∧
      min b (S.card + 1) ≤ T.card ∧
      ∀ x ∈ T, ∃ y ∈ S, ∃ a ∈ A, x + w = y + a := by
  by_cases full : Ico 0 (b : ℤ) ⊆ S
  · obtain ⟨w, hw⟩ := ha
    refine ⟨w, S, Subset.rfl, inside, ?_, fun y hy => ⟨y, hy, w, hw, rfl⟩⟩
    have hcard := card_le_card full
    rw [Int.card_Ico] at hcard
    omega
  have step := mt (window_closed A S b g ha diam span hg reps) full
  push Not at step
  obtain ⟨y, hy, a, ha, w, hw, hit, fresh⟩ := step
  refine ⟨w, insert (y + (a - w)) S, subset_insert _ _, insert_subset hit inside, ?_, ?_⟩
  · rw [card_insert_of_notMem fresh]
    exact min_le_right _ _
  · intro x hx
    rcases mem_insert.mp hx with rfl | hx
    · exact ⟨y, hy, a, ha, by omega⟩
    · exact ⟨x, hx, w, hw, rfl⟩

/-- Each summand may have its own gcd of differences dividing the same nonzero
integer g. A seed meeting every residue in the window lets us fill it. -/
private theorem fill_seed (A : ℕ → Finset ℤ) (b n : ℕ) (g : ℤ)
    (seed : Finset ℤ) (hg : g ≠ 0) (inside : seed ⊆ Ico 0 (b : ℤ))
    (reps : ∀ x ∈ Ico 0 (b : ℤ), ∃ y ∈ seed, g ∣ x - y)
    (nonempty : ∀ i < n, (A i).Nonempty)
    (diam : ∀ i < n, ∀ x ∈ A i, ∀ y ∈ A i, x - y ≤ (b : ℤ))
    (span : ∀ i < n, ∀ d : ℤ, (∀ x ∈ A i, ∀ y ∈ A i, d ∣ x - y) → d ∣ g)
    (many : b ≤ n + seed.card) :
    ∃ z : ℤ, ∀ x ∈ Ico 0 (b : ℤ), ∃ y ∈ seed, ∃ f : ℕ → ℤ,
      (∀ i < n, f i ∈ A i) ∧ z + x = y + ∑ i ∈ range n, f i := by
  suffices ∃ (z : ℤ) (S : Finset ℤ), seed ⊆ S ∧ S ⊆ Ico 0 (b : ℤ) ∧
      min b (n + seed.card) ≤ S.card ∧
      ∀ x ∈ S, ∃ y ∈ seed, ∃ f : ℕ → ℤ,
      (∀ i < n, f i ∈ A i) ∧ z + x = y + ∑ i ∈ range n, f i by
    obtain ⟨z, S, _, sub, size, all⟩ := this
    have eq : S = Ico 0 (b : ℤ) := eq_of_subset_of_card_le sub (by rw [Int.card_Ico]; omega)
    exact ⟨z, eq ▸ all⟩
  clear many
  induction n with
  | zero =>
    exact ⟨0, seed, Subset.rfl, inside, by omega, fun x hx =>
      ⟨x, hx, fun _ => 0, by simp, by simp⟩⟩
  | succ n ih =>
    obtain ⟨z, S, sub, hS, hs, hsums⟩ :=
      ih (fun i hi => nonempty i (by omega)) (fun i hi => diam i (by omega))
        (fun i hi => span i (by omega))
    have rp : ∀ x ∈ Ico 0 (b : ℤ), ∃ y ∈ S, y ∈ Ico 0 (b : ℤ) ∧ g ∣ x - y := by
      intro x hx
      obtain ⟨y, hy, eq⟩ := reps x hx
      exact ⟨y, sub hy, inside hy, eq⟩
    obtain ⟨w, T, st, ht, size, rel⟩ := grow_window (A n) S b g (nonempty n (by omega))
      (diam n (by omega)) (span n (by omega)) hg rp hS
    refine ⟨z + w, T, Subset.trans sub st, ht, by omega, ?_⟩
    intro x hx
    obtain ⟨y, hy, a, ha, eq⟩ := rel x hx
    obtain ⟨v, hv, f, hf, hsum⟩ := hsums y hy
    obtain ⟨t, hmem, tsum⟩ := extend_choice A n f hf a ha
    exact ⟨v, hv, t, hmem, by omega⟩

/-- Summing bounded spectra whose gcds divide g with a seed representing the
residues produces a run of at least n plus the size of the seed. -/
theorem terminal_sumset_seed (A : ℕ → Finset ℤ) (b n : ℕ) (g : ℤ)
    (seed : Finset ℤ) (hg : g ≠ 0) (inside : seed ⊆ Ico 0 (b : ℤ))
    (reps : ∀ x ∈ Ico 0 (b : ℤ), ∃ y ∈ seed, g ∣ x - y)
    (nonempty : ∀ i < n, (A i).Nonempty)
    (diam : ∀ i < n, ∀ x ∈ A i, ∀ y ∈ A i, x - y ≤ (b : ℤ))
    (span : ∀ i < n, ∀ d : ℤ, (∀ x ∈ A i, ∀ y ∈ A i, d ∣ x - y) → d ∣ g)
    (many : b ≤ n + seed.card) :
    ∃ z : ℤ, ∀ x ∈ Ico 0 ((n : ℤ) + seed.card), ∃ y ∈ seed, ∃ f : ℕ → ℤ,
      (∀ i < n, f i ∈ A i) ∧ z + x = y + ∑ i ∈ range n, f i := by
  induction n with
  | zero =>
    have size := card_le_card inside
    rw [Int.card_Ico] at size
    rw [show ((0 : ℕ) : ℤ) + seed.card = (b : ℤ) by omega]
    exact fill_seed A b 0 g seed hg inside reps nonempty diam span many
  | succ n ih =>
    by_cases last : n + 1 + seed.card = b
    · rw [show ((n + 1 : ℕ) : ℤ) + seed.card = (b : ℤ) by omega]
      exact fill_seed A b (n+1) g seed hg inside reps nonempty diam span many
    obtain ⟨z, prev⟩ := ih (fun i hi => nonempty i (by omega))
      (fun i hi => diam i (by omega)) (fun i hi => span i (by omega)) (by omega)
    have ne := nonempty n (by omega)
    let l := (A n).min' ne
    let h := (A n).max' ne
    have hl : l ∈ A n := (A n).min'_mem ne
    have hh : h ∈ A n := (A n).max'_mem ne
    have width := diam n (by omega) h hh l hl
    have strict : l < h := by
      by_contra hn
      have dvd := span n (by omega) 0 (by
        intro a am c cm
        have lo : l ≤ a := (A n).min'_le a am
        have hi : a ≤ h := (A n).le_max' a am
        have lo' : l ≤ c := (A n).min'_le c cm
        have hi' : c ≤ h := (A n).le_max' c cm
        rw [show a - c = 0 by omega])
      exact hg (zero_dvd_iff.mp dvd)
    refine ⟨z + l, ?_⟩
    intro x hx
    obtain ⟨lo, hi⟩ := mem_Ico.mp hx
    obtain ⟨a, ha, xt⟩ : ∃ a ∈ A n, x + l - a ∈ Ico 0 ((n : ℤ) + seed.card) := by
      by_cases small : x < (n : ℤ) + seed.card
      · exact ⟨l, hl, mem_Ico.mpr ⟨by omega, by omega⟩⟩
      · exact ⟨h, hh, mem_Ico.mpr ⟨by omega, by omega⟩⟩
    obtain ⟨y, hy, f, hf, eq⟩ := prev _ xt
    obtain ⟨t, hmem, tsum⟩ := extend_choice A n f hf a ha
    exact ⟨y, hy, t, hmem, by omega⟩

/-- A chain of n integer spectra of diameter at most b with gcd of differences
one has n+1 consecutive sums whenever b ≤ n+1. -/
theorem terminal_sumset (A : ℕ → Finset ℤ) (b n : ℕ) (hb : 0 < b)
    (nonempty : ∀ i < n, (A i).Nonempty)
    (diam : ∀ i < n, ∀ x ∈ A i, ∀ y ∈ A i, x - y ≤ (b : ℤ))
    (span : ∀ i < n, ∀ d : ℤ, (∀ x ∈ A i, ∀ y ∈ A i, d ∣ x - y) → d ∣ 1)
    (many : b ≤ n + 1) :
    ∃ z : ℤ, ∀ j : ℕ, j ≤ n → ∃ f : ℕ → ℤ,
      (∀ i < n, f i ∈ A i) ∧ z + j = ∑ i ∈ range n, f i := by
  obtain ⟨z, sums⟩ := terminal_sumset_seed A b n 1 {0} (by decide)
    (by simp [singleton_subset_iff, hb])
    (fun x _ => ⟨0, mem_singleton_self _, one_dvd _⟩)
    nonempty diam span (by simpa using many)
  refine ⟨z, fun j hj => ?_⟩
  obtain ⟨y, hy, f, hf, eq⟩ := sums j (by rw [card_singleton, mem_Ico]; omega)
  rw [mem_singleton] at hy
  exact ⟨f, hf, by omega⟩

/-- A chain of separated regions with bounded path spectra, closed through
outside paths realizing the seed offsets, has consecutive simple cycle lengths.
A singleton seed allows the closing path to be fixed, for example a single edge. -/
theorem terminal_sumset_cycles {V : Type} (G : SimpleGraph V) (x : ℕ → V)
    (S : ℕ → Set V) (A : ℕ → Finset ℤ) (b n : ℕ) (g : ℤ)
    (seed : Finset ℤ) (hg : g ≠ 0) (inside : seed ⊆ Ico 0 (b : ℤ))
    (reps : ∀ t ∈ Ico 0 (b : ℤ), ∃ y ∈ seed, g ∣ t - y)
    (nonempty : ∀ i < n, (A i).Nonempty)
    (diam : ∀ i < n, ∀ t ∈ A i, ∀ y ∈ A i, t - y ≤ (b : ℤ))
    (span : ∀ i < n, ∀ d : ℤ, (∀ t ∈ A i, ∀ y ∈ A i, d ∣ t - y) → d ∣ g)
    (many : b ≤ n + seed.card) (hb : 0 < b)
    (separate : ∀ i j, i < j → j < n → ∀ v ∈ S i, v ∈ S j → v = x j)
    (paths : ∀ i < n, ∀ t ∈ A i, ∃ p : G.Walk (x i) (x (i + 1)),
      p.IsPath ∧ (p.length : ℤ) = t ∧ ∀ v ∈ p.support, v ∈ S i)
    (offset : ℤ) (q : ℤ → G.Walk (x n) (x 0))
    (closing : ∀ y ∈ seed, (q y).IsPath ∧ ((q y).length : ℤ) = offset + y ∧
      ∀ v ∈ (q y).support, v ≠ x n → v ≠ x 0 → ∀ i < n, v ∉ S i)
    (long : ∀ y ∈ seed, ∀ f : ℕ → ℤ, (∀ i < n, f i ∈ A i) →
      3 ≤ offset + y + ∑ i ∈ range n, f i) :
    ∃ start : ℕ, 3 ≤ start ∧ ∀ j : ℕ, j < n + seed.card →
      ∃ y ∈ seed, ∃ p : G.Walk (x 0) (x n), p.IsPath ∧
        (p.append (q y)).IsCycle ∧ (p.append (q y)).length = start + j := by
  obtain ⟨z, sums⟩ := terminal_sumset_seed A b n g seed hg inside reps nonempty diam span many
  have lo : 3 ≤ offset + z := by
    obtain ⟨y, hy, f, hf, eq⟩ := sums 0 (mem_Ico.mpr ⟨le_rfl, by omega⟩)
    have := long y hy f hf
    omega
  refine ⟨(offset + z).toNat, by omega, ?_⟩
  intro j hj
  obtain ⟨y, hy, f, hf, eq⟩ := sums j (mem_Ico.mpr ⟨by omega, by omega⟩)
  obtain ⟨hq, lq, outside⟩ := closing y hy
  have ft : ∀ i < n, ((f i).toNat : ℤ) = f i := by
    intro i hi
    obtain ⟨p, _, len, _⟩ := paths i hi _ (hf i hi)
    omega
  obtain ⟨p, hp, lp, sp⟩ := terminal_series G n 0 x S (fun i => (f i).toNat)
    (fun _ => 0) (fun _ => 0) separate (by
      intro i hi _ _
      obtain ⟨p, hp, len, supp⟩ := paths i hi _ (hf i hi)
      exact ⟨p, hp, by simpa using congrArg Int.toNat len, supp⟩)
    (by simp) 0 (Nat.zero_le _)
  have plen : (p.length : ℤ) = ∑ i ∈ range n, f i := by
    rw [lp, zero_mul, add_zero, Nat.cast_sum]
    exact sum_congr rfl (fun i hi => ft i (mem_range.mp hi))
  refine ⟨y, hy, p, hp, hp.isCycle_append hq ?_ ?_, ?_⟩
  · intro v vp vq
    have hp' := hp.support_nodup
    have hq' := hq.support_nodup
    rw [← p.cons_tail_support, List.nodup_cons] at hp'
    rw [← (q y).cons_tail_support, List.nodup_cons] at hq'
    have ne : v ≠ x 0 := fun h => hp'.1 (h ▸ vp)
    rcases sp v (List.mem_of_mem_tail vp) with h | ⟨i, hi, hs⟩
    · exact ne h
    · exact outside v (List.mem_of_mem_tail vq) (fun h => hq'.1 (h ▸ vq)) ne i hi hs
  · omega
  · rw [SimpleGraph.Walk.length_append]
    omega

end Erdos64
