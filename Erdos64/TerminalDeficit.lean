module

public import Erdos64.MatchingQuotient

/-!
# Exact degree deficit under a matching contraction

Consider disjoint pairs of adjacent vertices, with no triangle on a
selected edge and no four-cycle anywhere. The external edges of every
block map bijectively to its quotient incidences. If the input has
minimum degree at least two, contracting each selected edge touching a
degree-two vertex saves one unit of deficit, including when both ends
have degree two.
-/

@[expose] public section

namespace Erdos64

variable {V W : Type}

/-- Total shortfall from degree three. -/
def degreeDeficit [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] : ℕ :=
  ∑ x, (3 - G.degree x)

/-- Selected unoriented edges with at least one degree-two endpoint.
The image in `Sym2` counts a selected terminal pair only once. -/
noncomputable def terminalEdges [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (f : V → V) : Finset (Sym2 V) := by
  classical
  exact (Finset.univ.filter fun x => G.degree x = 2 ∧ f x ≠ x).image fun x => s(x, f x)

variable {G : SimpleGraph V} {f : V → V}

section Terminals

variable [Fintype V] [DecidableRel G.Adj]

/-- Under minimum degree two only degree-two vertices contribute to D. -/
theorem degreeDeficit_eq_card (hd : 2 ≤ G.minDegree) :
    degreeDeficit G = (Finset.univ.filter fun x => G.degree x = 2).card := by
  rw [degreeDeficit, Finset.card_filter]
  apply Finset.sum_congr rfl
  intro x _
  have hx := hd.trans (G.minDegree_le_degree x)
  split <;> omega

theorem mem_terminalEdges_iff {e : Sym2 V} :
    e ∈ terminalEdges G f ↔ ∃ x, (G.degree x = 2 ∧ f x ≠ x) ∧ s(x, f x) = e := by
  classical
  simp only [terminalEdges, Finset.mem_image, Finset.mem_filter, Finset.mem_univ, true_and]

theorem terminalEdges_mem {x : V} (hdeg : G.degree x = 2) (hm : f x ≠ x) :
    s(x, f x) ∈ terminalEdges G f :=
  mem_terminalEdges_iff.mpr ⟨x,⟨hdeg,hm⟩,rfl⟩

theorem two_le_terminalEdges {x y : V} (hne : x ≠ y)
    (hx : G.degree x = 2) (hy : G.degree y = 2) (hm : f x ≠ x)
    (hn : f y ≠ y) (hd : f x ≠ y) : 2 ≤ (terminalEdges G f).card := by
  have he : s(x,f x) ≠ s(y,f y) := by
    intro h
    exact (Sym2.eq_iff.mp h).elim (fun hh => hne hh.1) (fun hh => hd hh.2)
  exact Finset.one_lt_card.mpr ⟨_,terminalEdges_mem hx hm,_,terminalEdges_mem hy hn,he⟩

end Terminals

namespace AdmissibleMatching

/-- A quotient whose vertices are the blocks of an admissible matching,
including the unmatched singletons. -/
theorem projection (M : AdmissibleMatching G f) :
    ∃ (W : Type) (π : V → W), Function.Surjective π ∧
      ∀ x y, π x = π y ↔ x = y ∨ f x = y := by
  let block (x : V) := s(x, f x)
  refine ⟨Set.range block, Set.rangeFactorization block, Set.rangeFactorization_surjective, ?_⟩
  intro x y
  constructor
  · intro h
    have heq : s(x, f x) = s(y, f y) := congrArg Subtype.val h
    exact (Sym2.eq_iff.mp heq).imp (fun hh => hh.1) (fun hh => hh.2)
  · rintro (rfl | rfl)
    · rfl
    · apply Subtype.ext
      change s(x, f x) = s(f x, f (f x))
      rw [M.inv x, Sym2.eq_swap]

variable [Fintype V] [DecidableRel G.Adj] [Fintype W] {π : V → W}
    [DecidableRel (G.map π).Adj]

/-- Exact degree of a contracted block. Here the four-cycle exclusion
appears as uniqueness of a common neighbor. No surjectivity or degree
hypothesis is needed for this local formula. -/
theorem quotient_degree [DecidableEq V] (M : AdmissibleMatching G f)
    (hu : ∀ ⦃a b x y : V⦄, a ≠ b → G.Adj a x → G.Adj b x → G.Adj a y → G.Adj b y → x = y)
    (hπ : ∀ x y, π x = π y ↔ x = y ∨ f x = y) (x : V) :
    (G.map π).degree (π x) = if f x = x then G.degree x else
      G.degree x + G.degree (f x) - 2 := by
  classical
  let S := (G.neighborFinset x).erase (f x) ∪ (G.neighborFinset (f x)).erase x
  have spec (z : V) : z ∈ S ↔ ∃ a, π a = π x ∧ G.Adj a z ∧ π x ≠ π z := by
    constructor
    · intro hz
      have aux (a : V) (ha : π a = π x) (h : G.Adj a z) (h' : z ≠ f a) :
          ∃ a, π a = π x ∧ G.Adj a z ∧ π x ≠ π z :=
        ⟨a, ha, h, fun e => ((hπ a z).mp (ha.trans e)).elim h.ne (Ne.symm h')⟩
      rcases Finset.mem_union.mp hz with h | h
      · obtain ⟨hzx, haz⟩ := Finset.mem_erase.mp h
        exact aux x rfl ((G.mem_neighborFinset _ _).mp haz) hzx
      · obtain ⟨hzx, haz⟩ := Finset.mem_erase.mp h
        exact aux (f x) ((hπ _ _).mpr (.inr (M.inv x)))
          ((G.mem_neighborFinset _ _).mp haz) (by rwa [M.inv x])
    · rintro ⟨a,ha,haz,hne⟩
      apply Finset.mem_union.mpr
      rcases (hπ x a).mp ha.symm with rfl | rfl
      · exact .inl (Finset.mem_erase.mpr ⟨fun h => hne ((hπ _ _).mpr (.inr h.symm)),
          (G.mem_neighborFinset _ _).mpr haz⟩)
      · exact .inr (Finset.mem_erase.mpr ⟨fun h => hne (congrArg π h.symm),
          (G.mem_neighborFinset _ _).mpr haz⟩)
  have he : (G.map π).neighborFinset (π x) = S.image π := by
    ext w
    rw [SimpleGraph.mem_neighborFinset, SimpleGraph.map_adj', Finset.mem_image]
    constructor
    · rintro ⟨hne,a,z,haz,ha,rfl⟩
      exact ⟨z, (spec z).mpr ⟨a,ha,haz,hne⟩, rfl⟩
    · rintro ⟨z,hz,rfl⟩
      obtain ⟨a,ha,haz,hne⟩ := (spec z).mp hz
      exact ⟨hne,a,z,haz,ha,rfl⟩
  have hi : Set.InjOn π ↑S := by
    intro z hz w hw hzw
    obtain ⟨a,ha,haz,hne⟩ := (spec z).mp hz
    obtain ⟨b,hb,hbw,_⟩ := (spec w).mp hw
    by_contra hdiff
    have fw := ((hπ z w).mp hzw).resolve_left hdiff
    have hm : f z ≠ z := fun h => hdiff (h.symm.trans fw)
    by_cases hab : a = b
    · subst b
      exact M.triangle z hm a haz.symm (fw.symm ▸ hbw.symm)
    have fb := ((hπ a b).mp (ha.trans hb.symm)).resolve_left hab
    have hma : f a ≠ a := fun h => hab (h.symm.trans fb)
    have haw : a ≠ w := fun h => hne (ha.symm.trans ((congrArg π h).trans hzw.symm))
    have hbz : b ≠ z := fun h => hne (hb.symm.trans (congrArg π h))
    have hab' : G.Adj a b := fb ▸ M.edge a hma
    have hzw' : G.Adj z w := fw ▸ M.edge z hm
    exact hbz (hu haw hab' hbw.symm haz hzw'.symm)
  rw [← SimpleGraph.card_neighborFinset_eq_degree, he, Finset.card_image_of_injOn hi]
  unfold S
  split
  next h =>
    rw [h, Finset.erase_eq_of_notMem (G.notMem_neighborFinset_self _), Finset.union_idempotent]
    rfl
  next h =>
    have ha := M.edge x h
    have hd : Disjoint ((G.neighborFinset x).erase (f x))
        ((G.neighborFinset (f x)).erase x) := by
      rw [Finset.disjoint_left]
      intro z hz hw
      exact M.triangle x h z ((G.mem_neighborFinset _ _).mp (Finset.mem_erase.mp hz).2)
        ((G.mem_neighborFinset _ _).mp (Finset.mem_erase.mp hw).2)
    rw [Finset.card_union_of_disjoint hd,
      Finset.card_erase_of_mem ((G.mem_neighborFinset _ _).mpr ha),
      Finset.card_erase_of_mem ((G.mem_neighborFinset _ _).mpr ha.symm),
      G.card_neighborFinset_eq_degree, G.card_neighborFinset_eq_degree]
    have := ha.degree_pos_left
    have := ha.degree_pos_right
    omega

/-- The quotient still has minimum degree at least two, so its deficit
counts exactly the degree-two blocks. -/
theorem quotient_minDegree_two [Nonempty W] (M : AdmissibleMatching G f)
    (hd : 2 ≤ G.minDegree) (hf : ¬ HasDyadicCycle G)
    (hs : Function.Surjective π) (hπ : ∀ x y, π x = π y ↔ x = y ∨ f x = y) :
    2 ≤ (G.map π).minDegree := by
  classical
  apply SimpleGraph.le_minDegree_of_forall_le_degree
  intro w
  obtain ⟨x,rfl⟩ := hs w
  rw [M.quotient_degree (by intro _ _ _ _; exact commonNeighbor_unique_of_no_dyadic hf) hπ]
  have hx := hd.trans (G.minDegree_le_degree x)
  have hy := hd.trans (G.minDegree_le_degree (f x))
  split <;> omega

/-- Every representative of a terminal block is itself a terminal. -/
theorem terminal_of_quotient_terminal (M : AdmissibleMatching G f)
    (hd : 2 ≤ G.minDegree) (hf : ¬ HasDyadicCycle G)
    (hπ : ∀ x y, π x = π y ↔ x = y ∨ f x = y)
    {x : V} (he : (G.map π).degree (π x) = 2) : G.degree x = 2 := by
  classical
  rw [M.quotient_degree (by intro _ _ _ _; exact commonNeighbor_unique_of_no_dyadic hf) hπ] at he
  have hx := hd.trans (G.minDegree_le_degree x)
  have hy := hd.trans (G.minDegree_le_degree (f x))
  split at he <;> omega

omit [Fintype W] [DecidableRel (G.map π).Adj] in
/-- Projecting the moved terminals counts the same objects as taking
the selected edges touching terminals. Both images identify the two
ends exactly when those ends are mates. -/
private theorem terminal_count [DecidableEq V] [DecidableEq W]
    (M : AdmissibleMatching G f) (hπ : ∀ x y, π x = π y ↔ x = y ∨ f x = y) :
    (terminalEdges G f).card =
      ((Finset.univ.filter fun x => G.degree x = 2 ∧ f x ≠ x).image π).card := by
  classical
  let A := Finset.univ.filter fun x => G.degree x = 2 ∧ f x ≠ x
  have ends (e : Sym2 V) (he : e ∈ terminalEdges G f) : ∃ x ∈ A, s(x, f x) = e := by
    obtain ⟨x,hx,h⟩ := mem_terminalEdges_iff.mp he
    exact ⟨x,Finset.mem_filter.mpr ⟨Finset.mem_univ _,hx⟩,h⟩
  choose rep hrep heq using ends
  apply Finset.card_bij (fun e he => π (rep e he))
  · exact fun e he => Finset.mem_image_of_mem π (hrep e he)
  · intro e he d hd h
    rw [← heq e he, ← heq d hd]
    rcases (hπ _ _).mp h with same | mate
    · rw [same]
    · rw [← mate, M.inv, Sym2.eq_swap]
  · intro w hw
    obtain ⟨x,hx,rfl⟩ := Finset.mem_image.mp hw
    obtain ⟨hdeg,hm⟩ := (Finset.mem_filter.mp hx).2
    have he := terminalEdges_mem hdeg hm
    refine ⟨s(x,f x),he,(hπ _ _).mpr ?_⟩
    exact (Sym2.eq_iff.mp (heq _ he)).imp (fun h => h.1) (fun h => h.2)

/-- Exact accounting with only the common-neighbor form of four-cycle
exclusion. In a block with two degree-two ends the old deficit is two
and the new deficit is one. Otherwise a moved block has zero deficit. -/
theorem quotient_deficit_of_unique (M : AdmissibleMatching G f)
    (hd : 2 ≤ G.minDegree)
    (hu : ∀ ⦃a b x y : V⦄, a ≠ b → G.Adj a x → G.Adj b x → G.Adj a y → G.Adj b y → x = y)
    (hs : Function.Surjective π) (hπ : ∀ x y, π x = π y ↔ x = y ∨ f x = y) :
    degreeDeficit (G.map π) + (terminalEdges G f).card = degreeDeficit G := by
  classical
  let T := (Finset.univ.filter fun x => G.degree x = 2 ∧ f x ≠ x).image π
  have key (x : V) : π x ∈ T ↔ f x ≠ x ∧ (G.degree x = 2 ∨ G.degree (f x) = 2) := by
    constructor
    · intro h
      obtain ⟨y,hy,heq⟩ := Finset.mem_image.mp h
      obtain ⟨hdeg,hm⟩ := (Finset.mem_filter.mp hy).2
      rcases (hπ x y).mp heq.symm with rfl | rfl
      · exact ⟨hm,Or.inl hdeg⟩
      · exact ⟨fun he => hm (congrArg f he),Or.inr hdeg⟩
    · rintro ⟨hm,hdeg | hdeg⟩
      · exact Finset.mem_image.mpr ⟨x,Finset.mem_filter.mpr ⟨Finset.mem_univ _,hdeg,hm⟩,rfl⟩
      · have hm' : f (f x) ≠ f x := by rw [M.inv]; exact hm.symm
        exact Finset.mem_image.mpr ⟨f x, Finset.mem_filter.mpr ⟨Finset.mem_univ _,hdeg,hm'⟩,
          (hπ _ _).mpr (.inr (M.inv x))⟩
  have count : (terminalEdges G f).card = ∑ w : W, if w ∈ T then 1 else 0 := by
    rw [M.terminal_count hπ, ← Finset.card_filter]
    change T.card = _
    congr 1
    ext y
    simp
  rw [count, degreeDeficit, degreeDeficit, ← Finset.sum_add_distrib,
    ← Finset.sum_fiberwise Finset.univ π (fun x => 3 - G.degree x)]
  refine Finset.sum_congr rfl ?_
  intro w _
  obtain ⟨x,rfl⟩ := hs w
  have fiber : (Finset.univ.filter fun y => π y = π x) = {x,f x} := by
    ext y
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert, Finset.mem_singleton]
    rw [eq_comm (a := π y), hπ]
    exact or_congr eq_comm eq_comm
  rw [fiber, M.quotient_degree hu hπ]
  have hx := hd.trans (G.minDegree_le_degree x)
  have hy := hd.trans (G.minDegree_le_degree (f x))
  by_cases h : f x = x
  · have he : π x ∉ T := fun he => (key x).mp he |>.1 h
    simp [h,he]
  rw [Finset.sum_insert (by simpa using Ne.symm h : x ∉ ({f x} : Finset V)), Finset.sum_singleton,
    ite_eq_right h]
  split
  next ht =>
    have := ((key x).mp ht).2
    omega
  next ht =>
    have hn : ¬(G.degree x = 2 ∨ G.degree (f x) = 2) := fun h' => ht ((key x).mpr ⟨h,h'⟩)
    omega

/-- The saved deficit is the number of distinct selected edges touching a
terminal, with no restriction on degrees above two. -/
theorem quotient_deficit (M : AdmissibleMatching G f)
    (hd : 2 ≤ G.minDegree) (hf : ¬ HasDyadicCycle G)
    (hs : Function.Surjective π) (hπ : ∀ x y, π x = π y ↔ x = y ∨ f x = y) :
    degreeDeficit (G.map π) + (terminalEdges G f).card = degreeDeficit G := by
  apply M.quotient_deficit_of_unique hd _ hs hπ
  intro _ _ _ _
  exact commonNeighbor_unique_of_no_dyadic hf

end AdmissibleMatching
end Erdos64
