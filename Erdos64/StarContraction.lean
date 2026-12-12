module

public import Erdos64.MatchingQuotient

/-!
# Contracting a closed neighborhood

Without a four-cycle no two different neighbors of the center can meet again
outside its closed neighborhood. Each neighbor has an edge leaving that
neighborhood even when it lies in a triangle through the center. These two
facts ensure minimum degree at least three after contraction.
-/

@[expose] public section

namespace Erdos64
namespace StarContraction

variable {V : Type} {G : SimpleGraph V} {v : V}

private abbrev Remaining (G : SimpleGraph V) (v : V) := {u : V // ¬ G.Adj v u}

private def center (G : SimpleGraph V) (v : V) : Remaining G v :=
  ⟨v, G.loopless.irrefl v⟩

/-- Delete the neighbors of v and attach all their outside neighbors at v. -/
private def contract (G : SimpleGraph V) (v : V) : SimpleGraph (Remaining G v) where
  Adj x y := x ≠ y ∧ (G.Adj x.val y.val ∨
    (x.val = v ∧ ∃ u, G.Adj v u ∧ G.Adj u y.val) ∨
    (y.val = v ∧ ∃ u, G.Adj v u ∧ G.Adj u x.val))
  symm := ⟨by
    rintro x y ⟨hne,h⟩
    refine ⟨hne.symm, ?_⟩
    rcases h with h | h | h
    · exact Or.inl h.symm
    · exact Or.inr (Or.inr h)
    · exact Or.inr (Or.inl h)⟩
  loopless := ⟨fun _ h => h.1 rfl⟩

private lemma adj_center {x : Remaining G v} (h : (contract G v).Adj (center G v) x) :
    ∃ u, G.Adj v u ∧ G.Adj u x.val := by
  rcases h.2 with h' | h' | h'
  · exact (x.property h').elim
  · exact h'.2
  · exact (h.1 (Subtype.ext h'.1.symm)).elim

private lemma adj_of_ne {x y : Remaining G v}
    (hx : x ≠ center G v) (hy : y ≠ center G v) (h : (contract G v).Adj x y) :
    G.Adj x.val y.val := by
  rcases h.2 with h' | h' | h'
  · exact h'
  · exact (hx (Subtype.ext h'.1)).elim
  · exact (hy (Subtype.ext h'.1)).elim

section Degree

variable [Fintype V] [DecidableRel G.Adj]

private theorem smaller (hd : 3 ≤ G.minDegree) (v : V) :
    Fintype.card (Remaining G v) < Fintype.card V := by
  apply Fintype.card_lt_of_injective_not_surjective Subtype.val Subtype.val_injective
  have hp := hd.trans (G.minDegree_le_degree v)
  obtain ⟨x,hx⟩ := (G.degree_pos_iff_exists_adj v).mp (by omega)
  intro hs
  obtain ⟨y,rfl⟩ := hs x
  exact y.property hx

private def UniqueCommon (G : SimpleGraph V) : Prop :=
  ∀ {a b x y : V}, a ≠ b → G.Adj a x → G.Adj b x → G.Adj a y → G.Adj b y → x = y

/-- A triangle consumes at most one additional neighbor of a spoke. -/
private theorem outside (hd : 3 ≤ G.minDegree) (hu : UniqueCommon G)
    {x : V} (hx : G.Adj v x) : ∃ y, y ≠ v ∧ ¬ G.Adj v y ∧ G.Adj x y := by
  classical
  by_contra h
  have hc (y : G.neighborSet x) (hy : y.val ≠ v) : G.Adj v y.val :=
    Classical.byContradiction fun hn => h ⟨y.val, hy, hn, y.property⟩
  let f : G.neighborSet x → Bool := fun y => decide (y.val = v)
  have hi : Function.Injective f := by
    intro y z he
    have hiff : y.val = v ↔ z.val = v := by simpa [f] using he
    apply Subtype.ext
    by_cases hy : y.val = v
    · exact hy.trans (hiff.mp hy).symm
    · exact hu hx.ne (hc y hy) y.property (hc z (mt hiff.mpr hy)) z.property
  have hk := Fintype.card_le_of_injective f hi
  rw [G.card_neighborSet_eq_degree, Fintype.card_bool] at hk
  have hp := hd.trans (G.minDegree_le_degree x)
  omega

private theorem at_center (hd : 3 ≤ G.minDegree) (hu : UniqueCommon G) (v : V)
    [DecidableRel (contract G v).Adj] :
    3 ≤ (contract G v).degree (center G v) := by
  classical
  choose y hn ho ha using (fun x : G.neighborSet v => outside hd hu
    (show G.Adj v x.val from x.property))
  let f : G.neighborSet v → (contract G v).neighborSet (center G v) := fun x =>
    ⟨⟨y x, ho x⟩, (show (contract G v).Adj (center G v) ⟨y x, ho x⟩ from
      ⟨fun e => hn x (congrArg Subtype.val e.symm), Or.inr (Or.inl ⟨rfl,x.val,x.property,ha x⟩)⟩)⟩
  have hi : Function.Injective f := by
    intro x z h
    have he : y x = y z := congrArg Subtype.val (congrArg Subtype.val h)
    have hz := ha z
    rw [← he] at hz
    exact Subtype.ext (hu (hn x) (ha x).symm x.property hz.symm z.property)
  have hk := Fintype.card_le_of_injective f hi
  rw [G.card_neighborSet_eq_degree, (contract G v).card_neighborSet_eq_degree] at hk
  exact (hd.trans (G.minDegree_le_degree v)).trans hk

private theorem away (hd : 3 ≤ G.minDegree) (hu : UniqueCommon G)
    (x : Remaining G v) (hx : x ≠ center G v)
    [DecidableRel (contract G v).Adj] : 3 ≤ (contract G v).degree x := by
  let p : (G.neighborSet x.val) → Remaining G v :=
    fun y => if h : G.Adj v y.val then center G v else ⟨y.val, h⟩
  have ha (y : G.neighborSet x.val) : (contract G v).Adj x (p y) := by
    have hy : G.Adj x.val y.val := y.property
    dsimp only [p]
    split
    · exact ⟨hx, Or.inr (Or.inr ⟨rfl, y.val, by assumption, hy.symm⟩)⟩
    · exact ⟨fun e => hy.ne (congrArg Subtype.val e), Or.inl hy⟩
  have hne (y : G.neighborSet x.val) : y.val ≠ v := by
    intro e
    have hy : G.Adj x.val y.val := y.property
    rw [e] at hy
    exact x.property hy.symm
  let f : G.neighborSet x.val → (contract G v).neighborSet x := fun y => ⟨p y, ha y⟩
  have hi : Function.Injective f := by
    intro y z h
    have he : p y = p z := congrArg Subtype.val h
    apply Subtype.ext
    dsimp only [p] at he
    split at he <;> split at he
    · exact hu (fun e => hx (Subtype.ext e)) y.property (by assumption)
        z.property (by assumption)
    · exact (hne z (congrArg Subtype.val he.symm)).elim
    · exact (hne y (congrArg Subtype.val he)).elim
    · exact congrArg (fun u : Remaining G v => u.val) he
  have hk := Fintype.card_le_of_injective f hi
  rw [G.card_neighborSet_eq_degree, (contract G v).card_neighborSet_eq_degree] at hk
  exact (hd.trans (G.minDegree_le_degree x.val)).trans hk

end Degree

/-- Keep the marked vertex when converting to a Mathlib walk. -/
private theorem cycle_at_start {n : ℕ} (C : CycleSequence G.Adj n) :
    ∃ p : G.Walk (C.vertex 0) (C.vertex 0), p.IsCycle ∧ p.length = n ∧
      ∀ i, 0 < i → i < n → p.getVert i = C.vertex (n-i) := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 3 := ⟨n - 3, by have := C.length_ge; omega⟩
  let p := (SimpleGraph.cycleGraph.cycle m).map C.toCopy.toHom
  have hp : p.IsCycle := SimpleGraph.cycleGraph.isCycle_cycle.map C.toCopy.injective
  have hl : p.length = m + 3 := by simp [p]
  change ∃ q : G.Walk (C.toCopy.toHom 0) (C.toCopy.toHom 0), q.IsCycle ∧ q.length = m + 3 ∧
    ∀ i, 0 < i → i < m+3 → q.getVert i = C.vertex (m+3-i)
  refine ⟨p, hp, hl, ?_⟩
  intro i hi hi'
  unfold p
  rw [SimpleGraph.Walk.getVert_map, SimpleGraph.cycleGraph.getVert_cycle (by omega)]
  change C.vertex ((m+3-i) % (m+3)) = C.vertex (m+3-i)
  rw [Nat.mod_eq_of_lt (by omega)]

/-- Any dyadic cycle in the quotient has to touch the contracted vertex. -/
private theorem rooted (hf : ¬HasDyadicCycle G) (hc : HasDyadicCycle (contract G v)) :
    ∃ (k : ℕ) (C : CycleSequence (contract G v).Adj (2 ^ k)),
      2 ≤ k ∧ C.vertex 0 = center G v := by
  classical
  obtain ⟨k,u,p,hk,hp,hl⟩ := hc
  have hz : center G v ∈ p.support := by
    by_contra h
    let T := CycleSequence.ofWalk p hp
    have hn (i : ℕ) : T.vertex i ≠ center G v := by
      intro e
      apply h
      rw [← e]
      exact p.getVert_mem_support i
    let D : CycleSequence G.Adj p.length := {
      length_ge := T.length_ge
      vertex := fun i => (T.vertex i).val
      vertex_injective := fun hi hj e => T.vertex_injective hi hj (Subtype.ext e)
      adjacent := fun i hi => adj_of_ne (hn i) (hn _) (T.adjacent _ hi)
    }
    obtain ⟨a,q,hq,hlq⟩ := D.exists_isCycle
    exact hf ⟨k,a,q,hk,hq,hlq.trans hl⟩
  let q := p.rotate (center G v) hz
  have hq : q.IsCycle := hp.rotate hz
  have e : q.length = 2 ^ k := by simpa [q] using hl
  refine ⟨k, ?_⟩
  rw [← e]
  exact ⟨CycleSequence.ofWalk q hq, hk, q.getVert_zero⟩

/-- If the incoming and outgoing edges meet the same spoke, replacing
the center by that spoke lifts a cycle without any change of length. -/
private theorem cycle_same {n : ℕ} (C : CycleSequence (contract G v).Adj n)
    (hC : C.vertex 0 = center G v)
    {x : V} (hx : G.Adj v x)
    (h1 : G.Adj x (C.vertex 1).val) (h2 : G.Adj x (C.vertex (n-1)).val) :
    ∃ (u : V) (p : G.Walk u u), p.IsCycle ∧ p.length = n := by
  have h := C.length_ge
  have hn (i : ℕ) (hi : i < n) (hp : i ≠ 0) : C.vertex i ≠ center G v :=
    fun e => hp (C.vertex_injective hi (by omega) (e.trans hC.symm))
  let F (i : ℕ) := if i = 0 then x else (C.vertex i).val
  apply CycleSequence.exists_isCycle
  refine ⟨h,F,?_,?_⟩
  · intro i j hi hj e
    dsimp only [F] at e
    split at e <;> split at e
    · omega
    · exact ((C.vertex j).property (e ▸ hx)).elim
    · exact ((C.vertex i).property (e.symm ▸ hx)).elim
    · exact C.vertex_injective hi hj (Subtype.ext e)
  · intro i hi
    by_cases h0 : i = 0
    · subst i
      simpa [F, Nat.mod_eq_of_lt (show 1 < n by omega)] using h1
    by_cases hlast : i + 1 = n
    · rw [hlast, Nat.mod_self]
      have e : n - 1 = i := by omega
      simpa [F, h0, e] using h2.symm
    have hs : i+1 < n := by omega
    have he := C.adjacent i hi
    rw [Nat.mod_eq_of_lt hs] at he ⊢
    simpa [F,h0] using adj_of_ne (hn i hi h0) (hn _ hs (by omega)) he

/-- With distinct spokes the replacement is the path y,v,x. All other
vertices of the quotient cycle occur outside the closed neighborhood. -/
private theorem cycle_distinct {n : ℕ} (C : CycleSequence (contract G v).Adj n)
    (hC : C.vertex 0 = center G v)
    {x y : V} (hx : G.Adj v x) (hy : G.Adj v y) (hxy : x ≠ y)
    (h1 : G.Adj x (C.vertex 1).val) (h2 : G.Adj y (C.vertex (n-1)).val) :
    ∃ p : G.Walk v v, p.IsCycle ∧ p.length = n + 2 ∧
      ∀ i, 2 ≤ i → i+1 < p.length → ¬ G.Adj v (p.getVert i) := by
  have h := C.length_ge
  let F (i : ℕ) := if i = 0 then v else if i = 1 then x else
    if i = n+1 then y else (C.vertex (i-1)).val
  have hz : F 0 = v := rfl
  have hf : F 1 = x := by simp [F]
  have hl : F (n+1) = y := by simp [F, show n ≠ 0 by omega]
  have hm (i : ℕ) (hi : 1 < i) (hi' : i ≤ n) : F i = (C.vertex (i-1)).val := by
    simp [F, show i ≠ 0 by omega, show i ≠ 1 by omega, show i ≠ n+1 by omega]
  have hn (i : ℕ) (hi : i < n) (hp : 0 < i) : C.vertex i ≠ center G v :=
    fun e => hp.ne' (C.vertex_injective hi (by omega) (e.trans hC.symm))
  have hm0 (i : ℕ) (hi : i < n+2) (he : F i = v) : i = 0 := by
    dsimp only [F] at he
    split at he
    · assumption
    split at he
    · exact (hx.ne he.symm).elim
    split at he
    · exact (hy.ne he.symm).elim
    exact (hn (i-1) (by omega) (by omega) (Subtype.ext he)).elim
  have hm1 (i : ℕ) (he : F i = x) : i = 1 := by
    dsimp only [F] at he
    split at he
    · exact (hx.ne he).elim
    split at he
    · assumption
    split at he
    · exact (hxy he.symm).elim
    exact ((C.vertex (i-1)).property (he.symm ▸ hx)).elim
  have hm2 (i : ℕ) (he : F i = y) : i = n+1 := by
    dsimp only [F] at he
    split at he
    · exact (hy.ne he).elim
    split at he
    · exact (hxy he).elim
    split at he
    · assumption
    exact ((C.vertex (i-1)).property (he.symm ▸ hy)).elim
  have inj {i j : ℕ} (hi : i < n+2) (hj : j < n+2) (he : F i = F j) : i = j := by
    by_cases hi0 : i = 0
    · exact hi0.trans (hm0 j hj (he.symm.trans (hi0 ▸ hz))).symm
    by_cases hi1 : i = 1
    · exact hi1.trans (hm1 j (he.symm.trans (hi1 ▸ hf))).symm
    by_cases hi2 : i = n+1
    · exact hi2.trans (hm2 j (he.symm.trans (hi2 ▸ hl))).symm
    have hj0 : j ≠ 0 := fun e => hi0 (hm0 i hi (he.trans (e ▸ hz)))
    have hj1 : j ≠ 1 := fun e => hi1 (hm1 i (he.trans (e ▸ hf)))
    have hj2 : j ≠ n+1 := fun e => hi2 (hm2 i (he.trans (e ▸ hl)))
    rw [hm i (by omega) (by omega), hm j (by omega) (by omega)] at he
    have := C.vertex_injective (i := i-1) (j := j-1) (by omega) (by omega) (Subtype.ext he)
    omega
  have hadj (i : ℕ) (hi : i < n+2) : G.Adj (F i) (F ((i+1) % (n+2))) := by
    by_cases hil : i = n+1
    · rw [hil, Nat.mod_self, hl, hz]
      exact hy.symm
    rw [Nat.mod_eq_of_lt (show i+1 < n+2 by omega)]
    by_cases hi0 : i = 0
    · rw [hi0, hz, hf]
      exact hx
    by_cases hi1 : i = 1
    · rw [hi1, hf, hm (1+1) (by omega) (by omega)]
      exact h1
    rw [hm i (by omega) (by omega)]
    by_cases hin : i = n
    · rw [hin, hl]
      exact h2.symm
    rw [hm (i+1) (by omega) (by omega), Nat.add_sub_cancel]
    have he := C.adjacent (i-1) (by omega)
    rw [show i-1+1 = i by omega, Nat.mod_eq_of_lt (show i < n by omega)] at he
    exact adj_of_ne (hn _ (by omega) (by omega)) (hn _ (by omega) (by omega)) he
  let D : CycleSequence G.Adj (n+2) := ⟨by omega, F, inj, hadj⟩
  obtain ⟨p,hp,hlen,hget⟩ := cycle_at_start D
  refine ⟨p,hp,hlen,?_⟩
  intro i hi hi'
  rw [hget i (by omega) (by omega)]
  change ¬ G.Adj v (F (n+2-i))
  rw [hm _ (by omega) (by omega)]
  exact (C.vertex _).property

end StarContraction

open StarContraction in
/-- Every vertex in a globally smallest counterexample lies on a simple
cycle of length two more than a power of two. The center has no chords
on this cycle. No regularity or triangle hypothesis is required. -/
theorem CounterexampleOrderMinimal.clean_cycle_through_add_two {V : Type} [Fintype V]
    {G : SimpleGraph V} [DecidableRel G.Adj] (hmin : CounterexampleOrderMinimal G)
    (hd : 3 ≤ G.minDegree) (hf : ¬ HasDyadicCycle G) (v : V) :
    ∃ (k : ℕ) (p : G.Walk v v), 2 ≤ k ∧ p.IsCycle ∧ p.length = 2 ^ k + 2 ∧
      ∀ i, 2 ≤ i → i+1 < p.length → ¬ G.Adj v (p.getVert i) := by
  classical
  let : Nonempty (Remaining G v) := ⟨center G v⟩
  have hu : UniqueCommon G := by
    intro _ _ _ _
    exact commonNeighbor_unique_of_no_dyadic hf
  have hdeg : 3 ≤ (contract G v).minDegree := by
    apply (contract G v).le_minDegree_of_forall_le_degree
    intro u
    by_cases he : u = center G v
    · rw [he]
      exact at_center hd hu v
    · exact away hd hu u he
  have hc : HasDyadicCycle (contract G v) := by
    by_contra h
    exact (smaller hd v).not_ge (hmin _ _ hdeg h)
  obtain ⟨k,C,hk,hC⟩ := rooted hf hc
  have h := C.length_ge
  have e1 := C.adjacent 0 (by omega)
  rw [hC, Nat.mod_eq_of_lt (show 0+1 < 2^k by omega)] at e1
  have e2 := C.adjacent (2^k-1) (by omega)
  rw [show 2^k-1+1 = 2^k by omega, Nat.mod_self, hC] at e2
  obtain ⟨x,hx,h1⟩ := adj_center e1
  obtain ⟨y,hy,h2⟩ := adj_center e2.symm
  by_cases hxy : x = y
  · subst y
    obtain ⟨u,p,hp,hl⟩ := cycle_same C hC hx h1 h2
    exact (hf ⟨k,u,p,hk,hp,hl⟩).elim
  · obtain ⟨p,hp,hl,hclean⟩ := cycle_distinct C hC hx hy hxy h1 h2
    exact ⟨k,p,hk,hp,hl,hclean⟩

/-- In particular, the lengths of simple cycles at *every* vertex must
meet the set 6, 10, 18, 34, ... . -/
theorem CounterexampleOrderMinimal.cycle_through_add_two {V : Type} [Fintype V]
    {G : SimpleGraph V} [DecidableRel G.Adj] (hmin : CounterexampleOrderMinimal G)
    (hd : 3 ≤ G.minDegree) (hf : ¬ HasDyadicCycle G) (v : V) :
    ∃ (k : ℕ) (p : G.Walk v v), 2 ≤ k ∧ p.IsCycle ∧ p.length = 2 ^ k + 2 := by
  obtain ⟨k,p,hk,hp,hl,-⟩ := hmin.clean_cycle_through_add_two hd hf v
  exact ⟨k,p,hk,hp,hl⟩

end Erdos64
