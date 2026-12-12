module

public import Erdos64.TwoCut
public import Erdos64.PathIntersection
public import Erdos64.MatchingBoundary
public import Erdos64.MatchingObstruction

@[expose] public section

/-!
# Path lengths across a matching cut of size two

The two shores can be chosen independently, since their supports are
disjoint. Thus forbidding one sum is a constraint on the entire Cartesian
product of the spectra. No regularity hypothesis on either shore is needed.
-/

namespace Erdos64

/-- Lengths of simple paths that stay on one side of a cut. -/
def shoreLengths {V : Type} (G : SimpleGraph V) (b : V → Bool) (side : Bool) (a c : V) :
    Set ℕ := {n | ∃ p : G.Walk a c, p.IsPath ∧ (∀ x ∈ p.support, b x = side) ∧ p.length = n}

/-- All sums of one length from each shore. -/
def linkSums (A B : Set ℕ) : Set ℕ := {s | ∃ i ∈ A, ∃ j ∈ B, s = i + j}

namespace TwoCut

variable {V : Type} {G : SimpleGraph V} {b : V → Bool} {a₀ a₁ c₀ c₁ : V}
variable (T : TwoCut G b a₀ a₁ c₀ c₁)

include T in
theorem avoids (hf : ¬ HasDyadicCycle G) {i j k : ℕ}
    (hi : i ∈ shoreLengths G b false a₀ a₁) (hj : j ∈ shoreLengths G b true c₀ c₁)
    (hk : 2 ≤ k) : i + j + 2 ≠ 2^k := by
  obtain ⟨p, hp, ha, rfl⟩ := hi
  obtain ⟨q, hq, hc, rfl⟩ := hj
  let r : G.Walk a₀ a₁ := .cons T.edge0 (q.concat T.edge1.symm)
  have hsup : r.support = a₀ :: (q.support ++ [a₁]) := by simp [r]
  have hout (x : V) (hx : b x = false) : x ∉ q.support := by
    intro h
    exact Bool.false_ne_true (hx.symm.trans (hc _ h))
  have hr : r.IsPath := by
    rw [SimpleGraph.Walk.isPath_def, hsup, List.nodup_cons, List.nodup_append_comm]
    simp [hout _ T.a0, hout _ T.a1, T.left, hq.support_nodup]
  intro he
  have hl : p.length + r.length = 2^k := by simp [r]; omega
  obtain ⟨x, h0, h1, hxp, hxr⟩ := path_conflict hf T.left hp hr hk hl
  simp [hsup, h0, h1, hout _ (ha _ hxp)] at hxr

include T in
theorem crossing {x y : V} (he : G.Adj x y) (hb : b x ≠ b y) :
    (x = a₀ ∧ y = c₀) ∨ (x = a₁ ∧ y = c₁) ∨
    (x = c₀ ∧ y = a₀) ∨ (x = c₁ ∧ y = a₁) := by
  cases hx : b x <;> cases hy : b y
  · exact False.elim (hb (hx.trans hy.symm))
  · rcases T.only x y he hx hy with h|h
    · exact .inl h
    · exact .inr (.inl h)
  · rcases T.only y x he.symm hy hx with h|h
    · exact .inr (.inr (.inl h.symm))
    · exact .inr (.inr (.inr h.symm))
  · exact False.elim (hb (hx.trans hy.symm))

include T in
theorem matching :
    ∃ f, AdmissibleMatching G f ∧ ∀ x y, G.Adj x y → (f x = y ↔ b x ≠ b y) := by
  apply AdmissibleMatching.exists_of_side b _ ⟨a₀,c₀,T.edge0,by rw [T.a0,T.c0]; decide⟩
  intro x y z he hy he' hz
  have h := T.crossing he hy
  have h' := T.crossing he' hz
  have ha := T.left
  have hc := T.right
  have h0 := T.a0
  have h1 := T.a1
  have h2 := T.c0
  have h3 := T.c1
  grind

include T in
theorem crosses_two {f : V → V} (M : AdmissibleMatching G f)
    (hc : ∀ x y, G.Adj x y → (f x = y ↔ b x ≠ b y)) {v : V} (p : G.Walk v v) :
    (matchedEdges f p).card ≤ 2 := by
  classical
  apply le_trans _ (Finset.card_le_two (a := s(a₀,c₀)) (b := s(a₁,c₁)))
  apply Finset.card_le_card
  intro e he
  induction e using Sym2.inductionOn with
  | _ x y =>
    obtain ⟨hm, hf⟩ := (mem_matchedEdges_iff p M.inv).mp he
    have hxy := p.adj_of_mem_edges hm
    rcases T.crossing hxy ((hc x y hxy).mp hf) with
      ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ <;> simp

include T in
theorem single [DecidableEq V] : AdmissibleMatching G (Equiv.swap a₀ c₀) := by
  obtain ⟨f, M, hc⟩ := T.matching
  have hmove (x : V) (hx : Equiv.swap a₀ c₀ x ≠ x) : f x = Equiv.swap a₀ c₀ x := by
    by_cases h : x = a₀
    · rw [h, Equiv.swap_apply_left]
      exact (hc _ _ T.edge0).mpr (by rw [T.a0, T.c0]; decide)
    by_cases h' : x = c₀
    · rw [h', Equiv.swap_apply_right]
      exact (hc _ _ T.edge0.symm).mpr (by rw [T.c0, T.a0]; decide)
    exact (hx (Equiv.swap_apply_of_ne_of_ne h h')).elim
  refine ⟨Equiv.swap_apply_self _ _, ?_, ?_, ⟨a₀, ?_⟩⟩
  · intro x hx
    rw [← hmove x hx]
    exact M.edge x ((hmove x hx).symm ▸ hx)
  · intro x hx
    rw [← hmove x hx]
    exact M.triangle x ((hmove x hx).symm ▸ hx)
  · rw [Equiv.swap_apply_left]
    exact T.edge0.ne.symm

include T in
theorem single_crosses [DecidableEq V] {x y : V} (h : G.Adj x y)
    (he : Equiv.swap a₀ c₀ x = y) :
    b x ≠ b y ∧ s(x,y) = s(a₀,c₀) := by
  by_cases h0 : x = a₀
  · rw [h0, Equiv.swap_apply_left] at he
    rw [h0, ← he, T.a0, T.c0]
    exact ⟨by decide, rfl⟩
  by_cases h1 : x = c₀
  · rw [h1, Equiv.swap_apply_right] at he
    rw [h1, ← he, T.a0, T.c0]
    exact ⟨by decide, Sym2.eq_swap⟩
  exact False.elim (h.ne ((Equiv.swap_apply_of_ne_of_ne h0 h1).symm.trans he))

include T in
theorem single_count [DecidableEq V] {v : V} (p : G.Walk v v) :
    (matchedEdges (Equiv.swap a₀ c₀) p).card ≤ 1 := by
  classical
  apply le_trans _ (Finset.card_singleton s(a₀,c₀)).le
  apply Finset.card_le_card
  intro e he
  induction e using Sym2.inductionOn with
  | _ x y =>
    obtain ⟨hm, hf⟩ := (mem_matchedEdges_iff p T.single.inv).mp he
    exact Finset.mem_singleton.mpr (T.single_crosses (p.adj_of_mem_edges hm) hf).2

theorem meets_cut {f : V → V} (M : AdmissibleMatching G f)
    (hb : ∀ x y, G.Adj x y → f x = y → b x ≠ b y) {v : V} (p : G.Walk v v)
    (hc : 0 < (matchedEdges f p).card) :
    ∃ x y, s(x,y) ∈ p.edges ∧ b x ≠ b y := by
  obtain ⟨e, he⟩ := Finset.card_pos.mp hc
  induction e using Sym2.inductionOn with
  | _ x y =>
    obtain ⟨hm, hf⟩ := (mem_matchedEdges_iff p M.inv).mp he
    exact ⟨x,y,hm,hb x y (p.adj_of_mem_edges hm) hf⟩

abbrev sums (G : SimpleGraph V) (b : V → Bool) (a₀ a₁ c₀ c₁ : V) : Set ℕ :=
  linkSums (shoreLengths G b false a₀ a₁) (shoreLengths G b true c₀ c₁)

include T in
theorem excludes (hf : ¬ HasDyadicCycle G) {s k : ℕ}
    (hs : s ∈ sums G b a₀ a₁ c₀ c₁) (hk : 2 ≤ k) : s + 2 ≠ 2^k := by
  obtain ⟨i, hi, j, hj, rfl⟩ := hs
  exact T.avoids hf hi hj hk

include T in
theorem opening {v : V} {p : G.Walk v v} (hp : p.IsCycle)
    (he : ∃ x y, s(x,y) ∈ p.edges ∧ b x ≠ b y) :
    ∃ s ∈ sums G b a₀ a₁ c₀ c₁, p.length = s + 2 := by
  obtain ⟨q, r, hq, hr, hq', hr', heq⟩ := T.extract hp he
  exact ⟨q.length + r.length, ⟨_, ⟨q,hq,hq',rfl⟩, _, ⟨r,hr,hr',rfl⟩, rfl⟩, heq⟩

private theorem lower_power {n : ℕ} (hn : 4 ≤ n) : 2 ≤ Nat.log 2 n :=
  (Nat.le_log_iff_pow_le (by decide) (by omega)).2 hn

variable [Fintype V] [Nonempty V] [DecidableRel G.Adj]

include T in
/-- A two-edge cut forces three different constraints on the same sumset.
All sums two below a dyadic length are forbidden. Some sum is a power of
two and some sum is one below a power of two, possibly at different scales. -/
theorem spectrum (hd : 3 ≤ G.minDegree) (hf : ¬ HasDyadicCycle G)
    (hmin : CounterexampleOrderMinimal G) :
    (∀ s ∈ sums G b a₀ a₁ c₀ c₁, ∀ k : ℕ, 2 ≤ k → s+2 ≠ 2^k) ∧
    (∃ s ∈ sums G b a₀ a₁ c₀ c₁, ∃ k : ℕ, 2 ≤ k ∧ s = 2^k) ∧
    (∃ s ∈ sums G b a₀ a₁ c₀ c₁, ∃ k : ℕ, 2 ≤ k ∧ s+1 = 2^k) := by
  classical
  refine ⟨fun _ hs _ hk => T.excludes hf hs hk, ?_, ?_⟩
  · obtain ⟨f,M,hc⟩ := T.matching
    obtain ⟨n,C,hg,_,_,hgap⟩ := M.even_gap hd hf hmin b hc
    obtain ⟨v,p,hp,hl,hcount⟩ := selectedSteps_exists_isCycle C M.inv
    have hc' := T.crosses_two M hc p
    have he := hcount.trans hg.2.2.1
    have hm := meets_cut M (b := b) (fun x y h => (hc x y h).mp) p (by omega)
    obtain ⟨s,hs,hs'⟩ := T.opening hp hm
    refine ⟨s,hs,_,lower_power hg.1,?_⟩
    unfold dyadicGap at he hgap
    omega
  · obtain ⟨v,p,hp,hl,hgap,hcount⟩ := T.single.cycle_gap hd hf hmin
    have hle := T.single_count p
    have hm := meets_cut T.single (b := b) (fun _ _ h e => (T.single_crosses h e).1) p (by omega)
    obtain ⟨s,hs,hs'⟩ := T.opening hp hm
    refine ⟨s,hs,_,lower_power hl,?_⟩
    unfold dyadicGap at hgap hcount
    omega

end TwoCut
end Erdos64
