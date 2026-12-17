module

public import Erdos64.ParityLift
public import Erdos64.PathIntersection
public import Mathlib.Data.Finset.SymmDiff
public import Mathlib.Data.Fintype.Powerset

/-! Two-step projections. Branch and middle vertices may overlap.
Only simplicity of the two sections to be spliced is needed. -/

@[expose] public section
namespace OzzyProjection
open SimpleGraph Erdos64

variable {X V : Type} {G : SimpleGraph V} {Q : SimpleGraph X}

/-- This comparison uses all smaller graphs of deficit at most two. -/
def TwoDeficitBound (n : ℕ) : Prop :=
  ∀ (U : Type) [Fintype U] [Nonempty U] (H : SimpleGraph U) [DecidableRel H.Adj],
    Fintype.card U < n → degreeDeficit H ≤ 2 → HasDyadicCycle H

structure Representation (Q : SimpleGraph X) (G : SimpleGraph V) where
  branch : X → V
  mid : X → X → V
  inj : Function.Injective branch
  steps : ∀ x y, Q.Adj x y → G.Adj (branch x) (mid x y) ∧ G.Adj (mid x y) (branch y)
  unique : ∀ x y a b, Q.Adj x y → Q.Adj a b → mid x y = mid a b →
    (x = a ∧ y = b) ∨ (x = b ∧ y = a)

variable (M : Representation Q G) {n : ℕ} (C : CycleSequence Q.Adj n)

def label (i : ℕ) := M.mid (C.vertex i) (C.vertex ((i+1)%n))

/-- The branch and middle lists need only be disjoint on the chosen cycle. -/
theorem clean_lift {k : ℕ} (size : n = 2 ^ k) (power : 2 ≤ k)
    (sep : ∀ i j, i < n → j < n → M.branch (C.vertex i) ≠ label M C j) :
    HasDyadicCycle G := by
  have hn := C.length_ge
  have step i (hi : i < n) := M.steps _ _ (C.adjacent i hi)
  let R : UniformPathRing G.Adj n 2 := {
    length_pos := by decide
    branch := fun i => M.branch (C.vertex i)
    branch_injective := fun hi hj h => C.vertex_injective hi hj (M.inj h)
    path := fun i j => match j with
      | 0 => M.branch (C.vertex i)
      | 1 => label M C i
      | _ => M.branch (C.vertex ((i+1)%n))
    start := fun _ _ => rfl
    finish := fun _ _ => rfl
    adjacent := by
      intro i hi j hj
      interval_cases j
      · exact (step i hi).1
      · exact (step i hi).2
    path_injective := by
      intro i hi j t hj ht h
      have h₀₁ := (step i hi).1.ne
      have h₁₂ := (step i hi).2.ne
      have h₀₂ := M.inj.ne (C.adjacent i hi).ne
      interval_cases j <;> interval_cases t <;>
        first | rfl | exact (h₀₁ h).elim | exact (h₀₁ h.symm).elim
              | exact (h₁₂ h).elim | exact (h₁₂ h.symm).elim
              | exact (h₀₂ h).elim | exact (h₀₂ h.symm).elim
    interior_avoids_branch := by
      intro i hi j hj hj' t ht
      obtain rfl : j = 1 := by omega
      exact (sep t i ht hi).symm
    interiors_disjoint := by
      intro i hi j hj hne u hu hu' v hv hv'
      obtain rfl : u = 1 := by omega
      obtain rfl : v = 1 := by omega
      exact fun eq => hne (C.edge_index_unique hi hj
        (M.unique _ _ _ _ (C.adjacent i hi) (C.adjacent j hj) eq))
  }
  obtain ⟨v,p,hp,len⟩ := R.exists_dyadicCycle (by omega) size (b := 1) (by decide)
  exact ⟨k+1,v,p,by omega,hp,len⟩

theorem forced_collision [Fintype V] [Fintype X] [Nonempty X] [DecidableRel Q.Adj]
    (small : TwoDeficitBound (Fintype.card V)) (free : ¬ HasDyadicCycle G)
    (lt : Fintype.card X < Fintype.card V) (budget : degreeDeficit Q ≤ 2) :
    ∃ k, 2 ≤ k ∧ ∃ C : CycleSequence Q.Adj (2 ^ k),
      ∃ i j, i < 2 ^ k ∧ j < 2 ^ k ∧ M.branch (C.vertex i) = label M C j := by
  obtain ⟨k,_,p,hk,hp,len⟩ := small X Q lt budget
  have cyc : CycleSequence Q.Adj (2 ^ k) := len ▸ CycleSequence.ofWalk p hp
  refine ⟨k,hk,cyc,?_⟩
  by_contra! sep
  exact free (clean_lift M cyc rfl hk (fun i j hi hj => sep i j hi hj))

/-- A section may start anywhere and may wrap around the listed walk. -/
structure Section (G : SimpleGraph V) (a : ℕ → V) (r : ℕ) : Prop where
  step : ∀ i, i < r → G.Adj (a i) (a (i+1))
  inj : ∀ i j, i ≤ r → j ≤ r → a i = a j → i = j

private theorem toPath {a : ℕ → V} {r : ℕ} (h : Section G a r) :
    ∃ p : G.Walk (a 0) (a r), p.IsPath ∧ p.length = r ∧
      ∀ z, z ∈ p.support ↔ ∃ i, i ≤ r ∧ a i = z := by
  induction r generalizing a with
  | zero =>
    refine ⟨.nil,.nil,rfl,?_⟩
    simp [eq_comm]
  | succ r ih =>
    have tail : Section G (fun i => a (i+1)) r :=
      ⟨fun i hi => h.step _ (by omega),
       fun i j hi hj eq => Nat.succ.inj (h.inj _ _ (by omega) (by omega) eq)⟩
    obtain ⟨p,hp,len,supp⟩ := ih tail
    have unused : a 0 ∉ p.support := by
      intro hz
      obtain ⟨i,hi,eq⟩ := (supp _).mp hz
      have := h.inj (i+1) 0 (by omega) (by omega) eq
      omega
    refine ⟨p.cons (h.step 0 (by omega)),hp.cons unused,by simp [len],?_⟩
    intro z
    rw [Walk.support_cons, List.mem_cons, supp]
    constructor
    · rintro (eq | ⟨i,hi,eq⟩)
      · exact ⟨0,by omega,eq.symm⟩
      · exact ⟨i+1,by omega,eq⟩
    · rintro ⟨_|i,hi,eq⟩
      · exact .inl eq.symm
      · exact .inr ⟨i,by omega,eq⟩

/-- Two simple sections of possibly nonsimple projections, even from
different smaller graphs, suffice if they have complementary lengths. -/
theorem splice {a b : ℕ → V} {r s k : ℕ} (ha : Section G a r) (hb : Section G b s)
    (left : b 0 = a 0) (right : b s = a r)
    (off : ∀ i j, i ≤ r → j ≤ s → a i = b j → i = 0 ∨ i = r)
    (power : 2 ≤ k) (size : r + s = 2 ^ k) : HasDyadicCycle G := by
  obtain ⟨p,hp,lp,sp⟩ := toPath ha
  obtain ⟨q,hq,lq,sq⟩ := toPath hb
  have bound : 3 ≤ 2 ^ k := le_trans (show 3 ≤ 2^2 by decide)
    (Nat.pow_le_pow_right (by decide) power)
  have hq' := (Walk.isPath_copy q left right).mpr hq
  have cyc := isCycle_of_disjoint_paths hp hq' (by rw [Walk.length_copy]; omega) (by
    rintro ⟨z,h₀,h₁,zp,zq⟩
    rw [Walk.support_copy] at zq
    obtain ⟨i,hi,rfl⟩ := (sp z).mp zp
    obtain ⟨j,hj,eq⟩ := (sq _).mp zq
    rcases off i j hi hj eq.symm with rfl | rfl
    · exact h₀ rfl
    · exact h₁ rfl)
  refine ⟨k,_,_,power,cyc,?_⟩
  rw [Walk.length_append, Walk.length_reverse, Walk.length_copy, lp, lq, size]

section Packing
open Finset
open scoped symmDiff
variable {A B R : Type} [DecidableEq A] [DecidableEq B] [DecidableEq R]

private def extraCol : Option (B ⊕ R) → Finset B
  | some (.inl b) => {b}
  | _ => ∅

private def extraRow : Option (B ⊕ R) → Finset R
  | some (.inr r) => {r}
  | _ => ∅

omit [DecidableEq B] [DecidableEq R] in
private theorem one_extra (e : Option (B ⊕ R)) :
    (extraCol e).card + (extraRow e).card ≤ 1 := by
  rcases e with _ | (b | r) <;> simp [extraCol, extraRow]

private theorem sym_card (s t : Finset A) : (s ∆ t).card ≤ s.card + t.card := by
  rw [Finset.symmDiff_def]
  exact le_trans (card_union_le _ _) (Nat.add_le_add
    (card_le_card sdiff_subset) (card_le_card sdiff_subset))

/-- A and B index full and degree-two columns. R indexes rows.
The cost of a selection is the number of chosen short columns plus
the number of odd rows. The inequality applies after arbitrary deletions. -/
theorem signature_bound [Fintype A] [Fintype B] [Fintype R]
    (σ : Finset A → Finset B → Finset R)
    (linear : ∀ a b c d, σ (a ∆ c) (b ∆ d) = σ a b ∆ σ c d)
    (noCheap : ∀ a b, b.card + (σ a b).card ≤ 2 → a = ∅ ∧ b = ∅) :
    2 ^ Fintype.card A * (Fintype.card B + Fintype.card R + 1) ≤ 2 ^ Fintype.card R := by
  let f : Finset A × Option (B ⊕ R) → Finset R :=
    fun (a,e) => σ a (extraCol e) ∆ extraRow e
  have inj : Function.Injective f := by
    rintro ⟨a,e⟩ ⟨c,g⟩ heq
    change σ a (extraCol e) ∆ extraRow e = σ c (extraCol g) ∆ extraRow g at heq
    have dist : σ (a ∆ c) (extraCol e ∆ extraCol g) = extraRow e ∆ extraRow g := by
      rw [linear]
      apply Finset.symmDiff_eq_empty.mp
      rw [symmDiff_symmDiff_symmDiff_comm, heq, Finset.symmDiff_eq_empty]
    have zero := noCheap (a ∆ c) (extraCol e ∆ extraCol g) (by
      rw [dist]
      have := sym_card (extraCol e) (extraCol g)
      have := sym_card (extraRow e) (extraRow g)
      have := one_extra e
      have := one_extra g
      omega)
    have ac := Finset.symmDiff_eq_empty.mp zero.1
    have eg := Finset.symmDiff_eq_empty.mp zero.2
    rw [ac, eg, symmDiff_right_inj] at heq
    subst c
    rcases e with _ | (b | r) <;> rcases g with _ | (b' | r') <;>
      simp_all only [extraCol, extraRow, singleton_ne_empty, empty_ne_singleton, singleton_inj]
  simpa only [Fintype.card_prod, Fintype.card_option, Fintype.card_sum,
    Fintype.card_finset] using Fintype.card_le_of_injective f inj

private def flip : Option R → Finset R
  | none => ∅
  | some x => {x}

/-- For the subcubic minimum, σ records odd rows plus the two
terminal membership bits. Every nonempty pair difference in F is
then an admissible support, simultaneously. -/
theorem difference_family [Fintype A] [Fintype R]
    (σ : Finset A → Finset R)
    (linear : ∀ a b, σ (a ∆ b) = σ a ∆ σ b)
    (two : Fintype.card R = Fintype.card A + 2) :
    ∃ F : Finset (Finset A), Fintype.card A + 3 ≤ 4 * F.card ∧
      ∀ a ∈ F, ∀ b ∈ F, (σ (a ∆ b)).card ≤ 2 := by
  let f : Finset A × Option R → Finset R := fun p => σ p.1 ∆ flip p.2
  let level (y : Finset R) := univ.filter (fun p => f p = y)
  obtain ⟨y,_,high⟩ := univ.exists_max_image (fun y => (level y).card) univ_nonempty
  have bound := univ.sum_le_card_nsmul (fun y => (level y).card) (level y).card high
  have total : ∑ z, (level z).card = Fintype.card (Finset A × Option R) := by
    simpa [level] using sum_card_fiberwise_eq_card_filter univ univ f
  rw [total, smul_eq_mul, card_univ, Fintype.card_prod, Fintype.card_option,
      Fintype.card_finset, Fintype.card_finset, two, pow_add, Nat.mul_assoc] at bound
  refine ⟨(level y).image Prod.fst,?_,?_⟩
  · have inj : Set.InjOn (fun p : Finset A × Option R => p.1) ↑(level y) := by
      rintro ⟨a,u⟩ ha ⟨b,v⟩ hb (eq : a = b)
      subst b
      have h := ((mem_filter.mp ha).2).trans ((mem_filter.mp hb).2).symm
      change σ a ∆ flip u = σ a ∆ flip v at h
      rw [symmDiff_right_inj] at h
      cases u <;> cases v <;> simp_all only [flip, singleton_ne_empty,
        empty_ne_singleton, singleton_inj]
    rw [card_image_of_injOn inj]
    exact Nat.le_of_mul_le_mul_left bound (by positivity)
  · intro a ha b hb
    obtain ⟨⟨a,u⟩,hu,rfl⟩ := mem_image.mp ha
    obtain ⟨⟨b,v⟩,hv,rfl⟩ := mem_image.mp hb
    have h := ((mem_filter.mp hu).2).trans ((mem_filter.mp hv).2).symm
    change σ a ∆ flip u = σ b ∆ flip v at h
    have dist : σ (a ∆ b) = flip u ∆ flip v := by
      rw [linear]
      apply Finset.symmDiff_eq_empty.mp
      rw [symmDiff_symmDiff_symmDiff_comm, h, Finset.symmDiff_eq_empty]
    change (σ (a ∆ b)).card ≤ 2
    rw [dist]
    apply le_trans (sym_card _ _)
    cases u <;> cases v <;> simp [flip]

end Packing

/-- In the incidence construction Y records the XOR of the two bit
lists. If a directed blocker T sees a changing bit for every distinct
pair at equal Y, the T-bits must distinguish the entire fibre. -/
theorem trace_bound {U Y I : Type} [Fintype U] [Fintype Y]
    (f : U → Y) (col : U → I → Bool) (T : Finset I)
    (hit : ∀ a b, f a = f b → a ≠ b → ∃ i ∈ T, col a i ≠ col b i) :
    Fintype.card U ≤ Fintype.card Y * 2 ^ T.card := by
  classical
  let g : U → Y × (↥T → Bool) := fun u => (f u, fun i => col u i)
  have inj : Function.Injective g := by
    intro a b eq
    by_contra ne
    obtain ⟨i,hi,diff⟩ := hit a b (congrArg Prod.fst eq) ne
    exact diff (congrArg (fun p : Y × (↥T → Bool) => p.2 ⟨i,hi⟩) eq)
  simpa [Fintype.card_prod, Fintype.card_fun] using Fintype.card_le_of_injective g inj

open scoped symmDiff in
/-- The endpoints of a maximal matching of representative repeated
edges separate every pair of supports in a subcubic fibre. -/
theorem vertex_bound {U : Type} [DecidableEq U] (F : Finset (Finset U)) (B : Finset U)
    (hit : ∀ a ∈ F, ∀ b ∈ F, a ≠ b → ∃ i ∈ B, i ∈ a ∆ b) :
    F.card ≤ 2 ^ B.card := by
  let g : ↥F → (↥B → Bool) := fun a i => decide (i.val ∈ a.val)
  have inj : Function.Injective g := by
    intro a b eq
    apply Subtype.ext
    by_contra ne
    obtain ⟨i,hi,hd⟩ := hit a.val a.property b.val b.property ne
    have same : decide (i ∈ a.val) = decide (i ∈ b.val) := congrFun eq ⟨i,hi⟩
    simp only [decide_eq_decide] at same
    simp [Finset.mem_symmDiff, same] at hd
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective g inj

end OzzyProjection
