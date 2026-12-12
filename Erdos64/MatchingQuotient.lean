module

public import Minimality

@[expose] public section

/-!
# Contracting a matching outside triangles

In a counterexample, different vertices have at most one common neighbor.
This prevents identifications of independent edges between matching
blocks. Excluding triangles on the matching edges also prevents
identifications of incident edges.
-/

namespace Erdos64

/-- The no-four-cycle condition in a form useful for contractions. -/
theorem commonNeighbor_unique_of_no_dyadic {V : Type} {G : SimpleGraph V}
    (hfree : ¬ HasDyadicCycle G) {a b x y : V} (hab : a ≠ b)
    (hax : G.Adj a x) (hbx : G.Adj b x) (hay : G.Adj a y) (hby : G.Adj b y) : x = y := by
  by_contra hxy
  have C : CycleSequence G.Adj 4 := {
    length_ge := by decide
    vertex := fun i => match i with
      | 0 => a
      | 1 => x
      | 2 => b
      | _ => y
    vertex_injective := by
      intro i j hi hj
      interval_cases i <;> interval_cases j <;>
        simp [hab, hab.symm, hxy, Ne.symm hxy, hax.ne, hax.ne.symm,
          hbx.ne, hbx.ne.symm, hay.ne, hay.ne.symm, hby.ne, hby.ne.symm]
    adjacent := by
      intro i hi
      interval_cases i
      · exact hax
      · exact hbx.symm
      · exact hby
      · exact hay.symm
  }
  obtain ⟨v, p, hp, hlen⟩ := C.exists_isCycle
  exact hfree ⟨2, v, p, by decide, hp, hlen⟩

/-- A nonempty matching encoded by an involution fixing the unmatched
vertices. Every moved pair is an edge lying on no triangle. -/
structure AdmissibleMatching {V : Type} (G : SimpleGraph V) (f : V → V) : Prop where
  inv : Function.Involutive f
  edge : ∀ x, f x ≠ x → G.Adj x (f x)
  triangle : ∀ x, f x ≠ x → ∀ z, G.Adj x z → ¬ G.Adj (f x) z
  moved : ∃ x, f x ≠ x

namespace AdmissibleMatching

variable {V W : Type} {G : SimpleGraph V} {f : V → V}

private theorem projection_exists (M : AdmissibleMatching G f) :
    ∃ (W : Type) (π : V → W), Function.Surjective π ∧
      ∀ x y, π x = π y ↔ x = y ∨ f x = y := by
  let block (x : V) : Set V := {x, f x}
  refine ⟨Set.range block, Set.rangeFactorization block, Set.rangeFactorization_surjective, ?_⟩
  intro x y
  constructor
  · intro h
    have heq : block x = block y := congrArg Subtype.val h
    have hm : y ∈ block x := heq.symm ▸ (show y ∈ block y from Set.mem_insert _ _)
    rcases Set.mem_insert_iff.mp hm with hxy | hxy
    · exact Or.inl hxy.symm
    · exact Or.inr (Set.mem_singleton_iff.mp hxy).symm
  · rintro (rfl | rfl)
    · rfl
    · apply Subtype.ext
      change block x = block (f x)
      unfold block
      rw [M.inv x, Set.pair_comm]

/-- Two crossing edges between the same blocks must coincide. A shared end
would give a triangle on a moved pair, while four ends give a four-cycle. -/
theorem crossing_unique (M : AdmissibleMatching G f) (hfree : ¬ HasDyadicCycle G)
    {π : V → W} (hπ : ∀ x y, π x = π y ↔ x = y ∨ f x = y)
    {a b z w : V} (haz : G.Adj a z) (hbw : G.Adj b w)
    (hne : π a ≠ π z) (hab : π a = π b) (hzw : π z = π w) : z = w := by
  by_contra hneq
  have hfw := ((hπ z w).mp hzw).resolve_left hneq
  have hmz : f z ≠ z := fun h => hneq (h.symm.trans hfw)
  by_cases heq : a = b
  · subst b
    exact M.triangle z hmz a haz.symm (hfw.symm ▸ hbw.symm)
  have hfb := ((hπ a b).mp hab).resolve_left heq
  have hma : f a ≠ a := fun h => heq (h.symm.trans hfb)
  have haw : a ≠ w := fun h => hne ((congrArg π h).trans hzw.symm)
  have hzb : z ≠ b := fun h => hne (hab.trans (congrArg π h).symm)
  have hzw' : G.Adj z w := hfw ▸ M.edge z hmz
  have hab' : G.Adj a b := hfb ▸ M.edge a hma
  exact hzb (commonNeighbor_unique_of_no_dyadic hfree haw haz hzw'.symm hab' hbw.symm)

variable [Fintype V] [DecidableRel G.Adj]

private theorem boundary_size [DecidableEq V] (M : AdmissibleMatching G f)
    (hd : 3 ≤ G.minDegree) (x : V) :
    3 ≤ ((G.neighborFinset x).erase (f x) ∪ (G.neighborFinset (f x)).erase x).card := by
  have hx := hd.trans (G.minDegree_le_degree x)
  by_cases h : f x = x
  · rw [h, Finset.erase_eq_of_notMem (G.notMem_neighborFinset_self _), Finset.union_idempotent]
    exact hx
  have hdisj : Disjoint ((G.neighborFinset x).erase (f x))
      ((G.neighborFinset (f x)).erase x) := by
    rw [Finset.disjoint_left]
    intro z hz hw
    exact M.triangle x h z ((G.mem_neighborFinset x z).mp (Finset.mem_erase.mp hz).2)
      ((G.mem_neighborFinset (f x) z).mp (Finset.mem_erase.mp hw).2)
  have hfx := hd.trans (G.minDegree_le_degree (f x))
  rw [Finset.card_union_of_disjoint hdisj,
    Finset.card_erase_of_mem ((G.mem_neighborFinset _ _).mpr (M.edge x h)),
    Finset.card_erase_of_mem ((G.mem_neighborFinset _ _).mpr (M.edge x h).symm),
    G.card_neighborFinset_eq_degree, G.card_neighborFinset_eq_degree]
  omega

/-- The contraction preserves the lower bound on minimum degree.
Every external edge of a block leads to a different neighboring block. -/
theorem quotient_minDegree [Fintype W] [Nonempty W] (M : AdmissibleMatching G f)
    (hd : 3 ≤ G.minDegree) (hfree : ¬ HasDyadicCycle G) {π : V → W}
    [DecidableRel (G.map π).Adj] (hs : Function.Surjective π)
    (hπ : ∀ x y, π x = π y ↔ x = y ∨ f x = y) :
    3 ≤ (G.map π).minDegree := by
  classical
  apply SimpleGraph.le_minDegree_of_forall_le_degree
  intro u
  obtain ⟨x, rfl⟩ := hs u
  let S := (G.neighborFinset x).erase (f x) ∪ (G.neighborFinset (f x)).erase x
  have out : ∀ z ∈ S, ∃ a, π a = π x ∧ G.Adj a z ∧ π a ≠ π z := by
    intro z hz
    have aux (a : V) (ha : π a = π x) (h : G.Adj a z) (h' : z ≠ f a) :
        ∃ a, π a = π x ∧ G.Adj a z ∧ π a ≠ π z :=
      ⟨a, ha, h, fun heq => ((hπ a z).mp heq).elim h.ne (Ne.symm h')⟩
    rcases Finset.mem_union.mp hz with h | h
    · obtain ⟨hzx, haz⟩ := Finset.mem_erase.mp h
      exact aux x rfl ((G.mem_neighborFinset _ _).mp haz) hzx
    · obtain ⟨hzx, haz⟩ := Finset.mem_erase.mp h
      exact aux (f x) ((hπ _ _).mpr (.inr (M.inv x)))
        ((G.mem_neighborFinset _ _).mp haz) (by rwa [M.inv x])
  refine (M.boundary_size hd x).trans ?_
  rw [← SimpleGraph.card_neighborFinset_eq_degree]
  apply Finset.card_le_card_of_injOn π
  · intro z hz
    obtain ⟨a, ha, haz, hne⟩ := out z hz
    exact ((G.map π).mem_neighborFinset _ _).mpr (ha ▸ SimpleGraph.map_adj_apply' haz hne)
  · intro z hz w hw heq
    obtain ⟨a, ha, haz, hne⟩ := out z hz
    obtain ⟨b, hb, hbw, _⟩ := out w hw
    exact M.crossing_unique hfree hπ haz hbw hne (ha.trans hb.symm) heq

/-- Contract every moved pair. The quotient is strictly smaller, so order
minimality forces a dyadic simple cycle in it. Every quotient edge is
witnessed by an edge in the original graph. -/
theorem quotient_cycle [Nonempty V] (M : AdmissibleMatching G f)
    (hd : 3 ≤ G.minDegree) (hfree : ¬ HasDyadicCycle G) (hmin : CounterexampleOrderMinimal G) :
    ∃ (W : Type) (π : V → W) (Q : SimpleGraph W),
      (∀ x y, π x = π y ↔ x = y ∨ f x = y) ∧
      (∀ u v, Q.Adj u v → ∃ x y, π x = u ∧ π y = v ∧ G.Adj x y) ∧ HasDyadicCycle Q := by
  classical
  obtain ⟨W, π, hs, hπ⟩ := M.projection_exists
  let : Fintype W := Fintype.ofSurjective π hs
  let : Nonempty W := Nonempty.map π inferInstance
  refine ⟨W, π, G.map π, hπ, ?_, ?_⟩
  · intro u v huv
    obtain ⟨x, y, hxy, hx, hy⟩ := ((SimpleGraph.map_adj' π G u v).mp huv).2
    exact ⟨x, y, hx, hy, hxy⟩
  · have hsmall : Fintype.card W < Fintype.card V := by
      apply Fintype.card_lt_of_surjective_not_injective π hs
      obtain ⟨x, hx⟩ := M.moved
      exact fun hi => hx (hi ((hπ _ _).mpr (.inr (M.inv x))))
    by_contra hnone
    exact hsmall.not_ge (hmin W (G.map π) (M.quotient_minDegree hd hfree hs hπ) hnone)

end AdmissibleMatching
end Erdos64
