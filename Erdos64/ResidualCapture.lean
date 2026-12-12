module

public import Erdos64.JointWitness
public import Erdos64.MatchingObstruction

/-!
# A joint obstruction on every remaining set of matching edges

`f` is the entire pool of independent edges, and `s` specifies the
ones selected. The same subset must support all the witnesses in
a capture statement. A selected edge must be used, an unselected
edge may instead be a chord.
-/

@[expose] public section
namespace Erdos64

variable {V : Type} {G : SimpleGraph V} {f : V → V}

namespace AdmissibleMatching

noncomputable def restrict (f : V → V) (U : Finset (Sym2 V)) (x : V) : V := by
  classical
  exact if s(x,f x) ∈ U then f x else x

theorem restrict_ne {S : Finset (Sym2 V)} {x y : V} (hne : x ≠ y) :
    restrict f S x = y ↔ f x = y ∧ s(x,y) ∈ S := by
  classical
  unfold restrict
  split
  · exact ⟨fun h => ⟨h,by rwa [← h]⟩,fun h => h.1⟩
  · rename_i hn
    exact ⟨fun h => (hne h).elim,fun h => (hn (h.1.symm ▸ h.2)).elim⟩

theorem restrict_extends {S T : Finset (Sym2 V)} (hst : S ⊆ T)
    (x : V) (hx : restrict f S x ≠ x) : restrict f T x = restrict f S x := by
  obtain ⟨ha,hb⟩ := (restrict_ne (Ne.symm hx)).mp (Eq.refl (restrict f S x))
  exact (restrict_ne hx.symm).mpr ⟨ha, hst hb⟩

theorem restrict_ok (M : AdmissibleMatching G f) {S : Finset (Sym2 V)}
    (hm : ∃ x, restrict f S x ≠ x) : AdmissibleMatching G (restrict f S) := by
  classical
  have eq (x : V) (hx : restrict f S x ≠ x) : f x = restrict f S x :=
    ((restrict_ne hx.symm).mp rfl).1
  refine ⟨?_,?_,?_,hm⟩
  · intro x
    by_cases hx : restrict f S x = x
    · rw [hx,hx]
    · obtain ⟨he,hm⟩ := (restrict_ne (Ne.symm hx)).mp (Eq.refl (restrict f S x))
      apply (restrict_ne hx).mpr
      exact ⟨by rw [← he]; exact M.inv _, by rwa [Sym2.eq_swap]⟩
  · intro x hx
    rw [← eq _ hx]
    exact M.edge x ((eq _ hx).symm ▸ hx)
  · intro x hx
    rw [← eq _ hx]
    exact M.triangle x ((eq _ hx).symm ▸ hx)

/-- Both endpoints are on this particular simple cycle. -/
def touches {n : ℕ} (C : CycleSequence G.Adj n) (e : Sym2 V) : Prop :=
  ∃ i j, i < n ∧ j < n ∧ i ≠ j ∧ s(C.vertex i,C.vertex j) = e

theorem gap_insert_iff [DecidableEq V] {n : ℕ} (C : CycleSequence G.Adj n)
    (S : Finset (Sym2 V)) {e : Sym2 V} (hn : ¬ touches C e) :
    GapWitness (restrict f (insert e S)) C ↔ GapWitness (restrict f S) C := by
  classical
  have hj (i j : ℕ) (hi : i < n) (hj : j < n) (hne : i ≠ j) :
      restrict f (insert e S) (C.vertex i) = C.vertex j ↔
      restrict f S (C.vertex i) = C.vertex j := by
    have hxy : C.vertex i ≠ C.vertex j := fun he => hne (C.vertex_injective hi hj he)
    have he : s(C.vertex i,C.vertex j) ≠ e := fun h => hn ⟨i,j,hi,hj,hne,h⟩
    simp only [restrict_ne hxy, Finset.mem_insert, he, false_or]
  have hstep : selectedSteps (restrict f (insert e S)) C = selectedSteps (restrict f S) C := by
    unfold selectedSteps
    congr 1
    ext i
    simp only [Finset.mem_filter]
    apply and_congr_right
    intro hi
    have hil := Finset.mem_range.mp hi
    apply hj i _ hil (Nat.mod_lt _ (by omega))
    exact fun h => (C.adjacent _ hil).ne (congrArg C.vertex h)
  unfold GapWitness
  rw [hstep]
  have hchord : NoMatchingChord (restrict f (insert e S)) C ↔
      NoMatchingChord (restrict f S) C := by
    constructor
    · intro h i j hij hlt he
      exact h i j hij hlt ((hj i j (hij.trans hlt) hlt hij.ne).mpr he)
    · intro h i j hij hlt he
      exact h i j hij hlt ((hj i j (hij.trans hlt) hlt hij.ne).mp he)
  rw [hchord]

/-- All witnesses at X already worked at R. -/
def inherited (G : SimpleGraph V) (f : V → V) (R X : Finset (Sym2 V)) : Prop :=
  ∀ n, ∀ C : CycleSequence G.Adj n,
    GapWitness (restrict f X) C → GapWitness (restrict f R) C

/-- At the same extension, every edge of T has both endpoints on a
new witness. This is stronger than individual witnesses at unrelated
extensions. -/
def captures (G : SimpleGraph V) (f : V → V) (R T Y : Finset (Sym2 V)) : Prop :=
  ∀ e ∈ T, ∃ n, ∃ C : CycleSequence G.Adj n,
    GapWitness (restrict f Y) C ∧ ¬ GapWitness (restrict f R) C ∧ touches C e

theorem capture_cube [DecidableEq V] {R X T : Finset (Sym2 V)}
    (hX : inherited G f R X) (ht : T.Nonempty)
    (hnew : ∀ S ⊆ T, S.Nonempty → ¬ inherited G f R (X ∪ S)) :
    ∃ S ⊆ T, S.Nonempty ∧ captures G f R T (X ∪ S) := by
  classical
  let W := Σ n, CycleSequence G.Adj n
  let active (w : W) (s : Finset (Sym2 V)) : Prop :=
    GapWitness (restrict f (X ∪ s)) w.2 ∧ ¬ GapWitness (restrict f R) w.2
  have h0 (w : W) : ¬ active w ∅ := by
    simp only [active, Finset.union_empty]
    exact fun h => h.2 (hX w.1 w.2 h.1)
  have hstable (w : W) (e : Sym2 V) (_ : e ∈ T) (hne : ¬ touches w.2 e)
      (s : Finset (Sym2 V)) (_ : s ⊆ T) (_ : e ∉ s) :
      active w (insert e s) ↔ active w s := by
    unfold active
    rw [Finset.union_insert, gap_insert_iff w.2 _ hne]
  have hcov (s : Finset (Sym2 V)) (hs : s ⊆ T) (hne : s.Nonempty) : ∃ w, active w s := by
    have h := hnew s hs hne
    unfold inherited at h
    push Not at h
    obtain ⟨n,C,hc,hn⟩ := h
    exact ⟨⟨n,C⟩,hc,hn⟩
  obtain ⟨s,hs,hne,h⟩ := joint_witness T ht active (fun w => touches w.2) h0 hstable hcov
  refine ⟨s,hs,hne,?_⟩
  intro e he
  obtain ⟨⟨n,C⟩,ha,htouch⟩ := h _ he
  exact ⟨n,C,ha.1,ha.2,htouch⟩

/-- Once the initial edges R have been fixed there is a largest-size
extension X producing no new witness. On *every* nonempty part of
the remainder a single selection captures the entire part. -/
theorem maximal_inherited [DecidableEq V] (G : SimpleGraph V) (f : V → V)
    (R U : Finset (Sym2 V)) (hru : R ⊆ U) :
    ∃ X, R ⊆ X ∧ X ⊆ U ∧ inherited G f R X ∧
      ∀ T ⊆ U \ X, T.Nonempty → ∃ S ⊆ T, S.Nonempty ∧ captures G f R T (X ∪ S) := by
  classical
  let pool := U.powerset.filter fun X => R ⊆ X ∧ inherited G f R X
  have hR : R ∈ pool :=
    Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr hru, Finset.Subset.rfl, fun _ _ h => h⟩
  obtain ⟨X,hX,hmax⟩ := Finset.exists_max_image pool Finset.card ⟨R,hR⟩
  obtain ⟨hx,hsub,hinh⟩ := Finset.mem_filter.mp hX
  have hxu := Finset.mem_powerset.mp hx
  refine ⟨X,hsub,hxu,hinh,?_⟩
  intro T ht hn
  apply capture_cube hinh hn
  intro S hs hne hbad
  have hsu : S ⊆ U := (hs.trans ht).trans Finset.sdiff_subset
  have hle := hmax (X ∪ S) (Finset.mem_filter.mpr
    ⟨Finset.mem_powerset.mpr (Finset.union_subset hxu hsu),
      hsub.trans Finset.subset_union_left, hbad⟩)
  obtain ⟨e,he⟩ := hne
  have hlt : X ⊂ X ∪ S := (Finset.ssubset_iff_of_subset Finset.subset_union_left).mpr
    ⟨e,Finset.mem_union_right _ he,(Finset.mem_sdiff.mp (ht (hs he))).2⟩
  exact (Finset.card_lt_card hlt).not_ge hle

/-- An escaping extension exists if every possible X that retains an
old witness but creates none has a nonempty uncapturable subset. -/
theorem escape_of_no_capture [DecidableEq V] {R U : Finset (Sym2 V)} (hru : R ⊆ U)
    (obstruction : ∀ X, R ⊆ X → X ⊆ U → inherited G f R X →
      (∃ n, ∃ C : CycleSequence G.Adj n, GapWitness (restrict f X) C) →
      ∃ T ⊆ U \ X, T.Nonempty ∧ ∀ S ⊆ T, S.Nonempty → ¬ captures G f R T (X ∪ S)) :
    ∃ X, R ⊆ X ∧ X ⊆ U ∧ ∀ n, ∀ C : CycleSequence G.Adj n,
      ¬ GapWitness (restrict f X) C := by
  obtain ⟨X,hx,hy,hi,hc⟩ := maximal_inherited G f R U hru
  refine ⟨X,hx,hy,?_⟩
  intro n C h
  obtain ⟨T,ht,hn,hno⟩ := obstruction X hx hy hi ⟨n,C,h⟩
  obtain ⟨S,hs,hne,hyes⟩ := hc T ht hn
  exact hno S hs hne hyes

end AdmissibleMatching
end Erdos64

namespace Erdos64.AdmissibleMatching

variable {V : Type} {G : SimpleGraph V} {f : V → V}

/-- Every pool edge appearing with both ends on a witness is either
not selected or actually a step of the selected witness. -/
theorem touched_step (M : AdmissibleMatching G f) {n : ℕ}
    {C : CycleSequence G.Adj n} {S : Finset (Sym2 V)}
    (hw : GapWitness (restrict f S) C) {x : V} (he : s(x,f x) ∈ S)
    (ht : touches C s(x,f x)) :
    ∃ i, i+1 < n ∧ s(C.vertex i, C.vertex (i+1)) = s(x,f x) ∧
      restrict f S (C.vertex i) = C.vertex (i+1) := by
  have aux (i j : ℕ) (hij : i < j) (hj : j < n)
      (h : s(C.vertex i,C.vertex j) = s(x, f x)) :
      j = i+1 ∧ restrict f S (C.vertex i) = C.vertex j := by
    have hne : C.vertex i ≠ C.vertex j :=
      fun hh => hij.ne (C.vertex_injective (hij.trans hj) hj hh)
    have hf : f (C.vertex i) = C.vertex j := by
      rcases Sym2.eq_iff.mp h with h | h
      · rw [h.1,h.2]
      · rw [h.1,h.2,M.inv x]
    have hr := (restrict_ne hne).mpr (And.intro hf (h.symm ▸ he : s(C.vertex i,C.vertex j) ∈ S))
    exact ⟨hw.2.2.2 i j hij hj hr,hr⟩
  obtain ⟨i,j,hi,hj,hne,heq⟩ := ht
  rcases lt_or_gt_of_ne hne with h | h
  · obtain ⟨rfl,hr⟩ := aux i j h hj heq
    exact ⟨i,hj,heq,hr⟩
  · rw [Sym2.eq_swap] at heq
    obtain ⟨rfl,hr⟩ := aux j i h hi heq
    exact ⟨j,hi,heq,hr⟩

/-- A surviving initial witness cannot touch even one newly selected
pool edge. An extra step changes its gap equation and a chord disqualifies it. -/
theorem survivor_avoids (M : AdmissibleMatching G f) {n : ℕ}
    {C : CycleSequence G.Adj n} {R X : Finset (Sym2 V)} (hsub : R ⊆ X)
    (hr : GapWitness (restrict f R) C) (hx : GapWitness (restrict f X) C)
    {x : V} (he : s(x,f x) ∈ X) (hn : s(x,f x) ∉ R) : ¬ touches C s(x,f x) := by
  classical
  intro ht
  obtain ⟨i,hi,heq,hstep⟩ := M.touched_step hx he ht
  let steps (U : Finset (Sym2 V)) := (Finset.range n).filter
    fun k => restrict f U (C.vertex k) = C.vertex ((k+1)%n)
  have eq : (steps R).card = (steps X).card := by
    change selectedSteps _ _ = selectedSteps _ _
    exact hr.2.2.1.trans hx.2.2.1.symm
  have hs : steps R ⊆ steps X := by
    intro j hj
    obtain ⟨hjr,hj⟩ := Finset.mem_filter.mp hj
    have hne := (C.adjacent j (Finset.mem_range.mp hjr)).ne
    obtain ⟨h1,h2⟩ := (restrict_ne hne).mp hj
    exact Finset.mem_filter.mpr ⟨hjr,(restrict_ne hne).mpr ⟨h1,hsub h2⟩⟩
  have hfix : i ∈ steps X :=
    Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega),by rwa [Nat.mod_eq_of_lt hi]⟩
  have hin := (Finset.eq_of_subset_of_card_le hs eq.ge).symm ▸ hfix
  have hi' := (Finset.mem_filter.mp (show i ∈ steps R from hin)).2
  rw [Nat.mod_eq_of_lt hi] at hi'
  have hne : C.vertex i ≠ C.vertex (i+1) :=
    fun h => (Nat.ne_of_lt (Nat.lt_succ_self i)) (C.vertex_injective (by omega) hi h)
  exact hn (heq ▸ ((restrict_ne hne).mp hi').2)

end Erdos64.AdmissibleMatching
