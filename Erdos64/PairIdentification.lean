module

public import Erdos64.MatchingQuotient

/-!
# Identifying two vertices

Identifying two distinct vertices gives a smaller graph of minimum degree
at least three whenever each of their common neighbors has degree at least
four. The merged vertex itself has at least three neighbors because absence
of a four-cycle leaves at most one common neighbor. A forced dyadic cycle
opens into a simple path with the two original vertices as endpoints.
-/

@[expose] public section

namespace Erdos64
namespace PairIdentification

variable {V : Type} {G : SimpleGraph V} {a b : V}

/-- The vertex b is represented by a. -/
private abbrev Remaining (b : V) := {u : V // u ≠ b}

private def center (h : a ≠ b) : Remaining b := ⟨a, h⟩

private def identify [DecidableEq V] (h : a ≠ b) (z : V) : Remaining b :=
  if hz : z = b then center h else ⟨z,hz⟩

section Projection

variable [DecidableEq V] (h : a ≠ b)

private lemma identify_a : identify h a = center h := by simp [identify,center,h]
private lemma identify_b : identify h b = center h := by simp [identify]
private lemma identify_same (z : Remaining b) : identify h z.val = z := by
  simp [identify,z.property]

private lemma fiber {z : V} : identify h z = center h ↔ z = a ∨ z = b := by
  by_cases hz : z = b
  · simp [hz, identify_b]
  · simp [identify, hz, center]

private lemma single {z : V} {w : Remaining b} (hw : w ≠ center h)
    (e : identify h z = w) : z = w.val := by
  by_cases hz : z = b
  · exact (hw (e.symm.trans ((fiber h).mpr (Or.inr hz)))).elim
  · simp only [identify, hz, ↓reduceDIte] at e
    exact congrArg (fun u : Remaining b => u.val) e

private theorem adj_away {x y : Remaining b} (hx : x ≠ center h)
    (hy : y ≠ center h) (he : (G.map (identify h)).Adj x y) : G.Adj x.val y.val := by
  obtain ⟨u,v,hadj,hu,hv⟩ := ((SimpleGraph.map_adj' _ _ _ _).mp he).2
  rwa [← single h hx hu, ← single h hy hv]

private theorem adj_center {w : Remaining b} (he : (G.map (identify h)).Adj (center h) w) :
    ∃ z, (z = a ∨ z = b) ∧ G.Adj z w.val := by
  obtain ⟨u,v,hadj,hu,hv⟩ := ((SimpleGraph.map_adj' _ _ _ _).mp he).2
  exact ⟨u, (fiber h).mp hu, single h he.ne.symm hv ▸ hadj⟩

variable [Fintype V] [DecidableRel G.Adj]

private theorem center_degree (hd : 3 ≤ G.minDegree) (hf : ¬HasDyadicCycle G)
    [DecidableRel (G.map (identify h)).Adj] :
    3 ≤ (G.map (identify h)).degree (center h) := by
  let A := (G.neighborFinset a).erase b
  let B := (G.neighborFinset b).erase a
  have hc : (A ∩ B).card ≤ 1 := by
    apply Finset.card_le_one.mpr
    intro z hz w hw
    simp only [A, B, Finset.mem_inter, Finset.mem_erase, SimpleGraph.mem_neighborFinset] at hz hw
    exact commonNeighbor_unique_of_no_dyadic hf h hz.1.2 hz.2.2 hw.1.2 hw.2.2
  have ha : 2 ≤ A.card := by
    have hp := Finset.pred_card_le_card_erase (s := G.neighborFinset a) (a := b)
    rw [G.card_neighborFinset_eq_degree] at hp
    have hda := hd.trans (G.minDegree_le_degree a)
    unfold A
    omega
  have hb : 2 ≤ B.card := by
    have hp := Finset.pred_card_le_card_erase (s := G.neighborFinset b) (a := a)
    rw [G.card_neighborFinset_eq_degree] at hp
    have hdb := hd.trans (G.minDegree_le_degree b)
    unfold B
    omega
  have hab : 3 ≤ (A ∪ B).card := by
    have := Finset.card_union_add_card_inter A B
    omega
  have he (z : V) (hz : z ∈ A ∪ B) : identify h z ≠ center h := by
    simp only [A, B, Finset.mem_union, Finset.mem_erase, SimpleGraph.mem_neighborFinset] at hz
    intro e
    rcases hz with ⟨hn,hz⟩ | ⟨hn,hz⟩
    · exact ((fiber h).mp e).elim hz.ne.symm hn
    · exact ((fiber h).mp e).elim hn hz.ne.symm
  refine hab.trans ?_
  rw [← SimpleGraph.card_neighborFinset_eq_degree]
  apply Finset.card_le_card_of_injOn (identify h)
  · intro z hz
    apply (SimpleGraph.mem_neighborFinset ..).mpr
    apply (SimpleGraph.map_adj' ..).mpr
    refine ⟨(he z hz).symm,?_⟩
    rcases Finset.mem_union.mp hz with hm | hm
    · exact ⟨a,z,(G.mem_neighborFinset ..).mp (Finset.mem_erase.mp hm).2,identify_a h,rfl⟩
    · exact ⟨b,z,(G.mem_neighborFinset ..).mp (Finset.mem_erase.mp hm).2,identify_b h,rfl⟩
  · intro z hz w hw e
    exact (single h (he w hw) e).trans (single h (he w hw) rfl).symm

private theorem other_degree (hd : 3 ≤ G.minDegree)
    (hhigh : ∀ x, G.Adj a x → G.Adj b x → 4 ≤ G.degree x)
    (w : Remaining b) (hw : w ≠ center h) [DecidableRel (G.map (identify h)).Adj] :
    3 ≤ (G.map (identify h)).degree w := by
  let S := if G.Adj a w.val ∧ G.Adj b w.val then
    (G.neighborFinset w.val).erase b else G.neighborFinset w.val
  have hc : 3 ≤ S.card := by
    unfold S
    split
    · rename_i hh
      have hp := Finset.pred_card_le_card_erase (s := G.neighborFinset w.val) (a := b)
      rw [G.card_neighborFinset_eq_degree] at hp
      have := hhigh _ hh.1 hh.2
      omega
    · exact hd.trans (G.minDegree_le_degree _)
  have hsub (z : V) (hz : z ∈ S) : G.Adj w.val z := by
    apply (G.mem_neighborFinset ..).mp
    unfold S at hz
    split at hz
    · exact (Finset.mem_erase.mp hz).2
    · exact hz
  have him : a ∈ S → b ∉ S := by
    intro ha hb
    have hadj := And.intro (hsub _ ha).symm (hsub _ hb).symm
    rw [show S = (G.neighborFinset w.val).erase b by simp [S,hadj]] at hb
    exact (Finset.mem_erase.mp hb).1 rfl
  refine hc.trans ?_
  rw [← SimpleGraph.card_neighborFinset_eq_degree]
  apply Finset.card_le_card_of_injOn (identify h)
  · intro z hz
    apply (SimpleGraph.mem_neighborFinset ..).mpr
    apply (SimpleGraph.map_adj' ..).mpr
    exact ⟨fun e => (hsub _ hz).ne (single h hw e.symm).symm, _,_,hsub _ hz,identify_same h w,rfl⟩
  · intro z hz u hu e
    by_cases he : identify h u = center h
    · rcases (fiber h).mp he with rfl | rfl <;>
        rcases (fiber h).mp (e.trans he) with rfl | rfl
      · rfl
      · exact (him hu hz).elim
      · exact (him hz hu).elim
      · rfl
    exact (single h he e).trans (single h he rfl).symm

end Projection

private theorem path_of_sequence (n : ℕ) (F : ℕ → V)
    (hinj : ∀ i j, i ≤ n → j ≤ n → F i = F j → i = j)
    (hadj : ∀ i, i < n → G.Adj (F i) (F (i+1))) :
    ∃ p : G.Walk (F 0) (F n), p.IsPath ∧ p.length = n := by
  have aux (m : ℕ) (f : ℕ → V)
      (he : ∀ i, i < m → G.Adj (f i) (f (i+1))) :
      ∃ p : G.Walk (f 0) (f m), p.length = m ∧ ∀ i, i ≤ m → p.getVert i = f i := by
    induction m generalizing f with
    | zero => exact ⟨.nil, rfl, fun i hi => by rw [show i = 0 by omega]; rfl⟩
    | succ m ih =>
      obtain ⟨p,hp,hget⟩ := ih (fun i => f (i+1)) (fun i hi => he _ (by omega))
      refine ⟨.cons (he 0 (by omega)) p, by simp [hp],?_⟩
      intro i hi
      cases i with
      | zero => rfl
      | succ i =>
        rw [SimpleGraph.Walk.getVert_cons_succ]
        exact hget i (by omega)
  obtain ⟨p,hp,hget⟩ := aux n F hadj
  refine ⟨p,?_,hp⟩
  apply p.isPath_iff_injective_get_support.mpr
  intro i j he
  have hlen := p.length_support
  have hi : i.val ≤ n := by omega
  have hj : j.val ≤ n := by omega
  apply Fin.ext
  apply hinj _ _ hi hj
  simpa only [List.get_eq_getElem, SimpleGraph.Walk.support_getElem_eq_getVert,
    hget _ hi, hget _ hj] using he

/-- Every dyadic cycle in the quotient must use the identified vertex. -/
private theorem rooted [DecidableEq V] (h : a ≠ b) (hf : ¬HasDyadicCycle G)
    (hc : HasDyadicCycle (G.map (identify h))) :
    ∃ (k : ℕ) (C : CycleSequence (G.map (identify h)).Adj (2 ^ k)),
      2 ≤ k ∧ C.vertex 0 = center h := by
  obtain ⟨k,u,p,hk,hp,hl⟩ := hc
  have hz : center h ∈ p.support := by
    by_contra hbad
    let T := CycleSequence.ofWalk p hp
    have hn (i : ℕ) : T.vertex i ≠ center h := by
      intro e
      apply hbad
      rw [← e]
      exact p.getVert_mem_support i
    let D : CycleSequence G.Adj p.length := {
      length_ge := T.length_ge
      vertex := fun i => (T.vertex i).val
      vertex_injective := fun hi hj e => T.vertex_injective hi hj (Subtype.ext e)
      adjacent := fun i hi => adj_away h (hn i) (hn _) (T.adjacent _ hi)
    }
    obtain ⟨x,q,hq,hlq⟩ := D.exists_isCycle
    exact hf ⟨k,x,q,hk,hq,hlq.trans hl⟩
  let q := p.rotate (center h) hz
  have hq : q.IsCycle := hp.rotate hz
  have e : q.length = 2 ^ k := by simpa [q] using hl
  refine ⟨k, ?_⟩
  rw [← e]
  exact ⟨CycleSequence.ofWalk q hq, hk, q.getVert_zero⟩

/-- Opening the quotient at the identified vertex. A return to the same
end would contradict dyadic avoidance in the input. -/
private theorem open_cycle [DecidableEq V] (h : a ≠ b) (hf : ¬HasDyadicCycle G)
    {k : ℕ} (hk : 2 ≤ k) (C : CycleSequence (G.map (identify h)).Adj (2 ^ k))
    (hC : C.vertex 0 = center h) :
    ∃ p : G.Walk a b, p.IsPath ∧ p.length = 2 ^ k := by
  let n := 2^k
  have hlen : 3 ≤ n := C.length_ge
  have e1 := C.adjacent 0 (by exact lt_of_lt_of_le (by decide : 0 < 3) hlen)
  rw [hC, Nat.mod_eq_of_lt (show 0+1 < 2^k by omega)] at e1
  have e2 := C.adjacent (n-1) (by omega)
  rw [show n-1+1 = 2^k by omega, Nat.mod_self, hC] at e2
  obtain ⟨u,hu,h1⟩ := adj_center h e1
  obtain ⟨w,hw,h2⟩ := adj_center h e2.symm
  let F (i : ℕ) := if i = 0 then u else if i = n then w else (C.vertex i).val
  have hz : F 0 = u := rfl
  have hl : F n = w := by simp [F, show n ≠ 0 by omega]
  have hm (i : ℕ) (hi : 0 < i) (hi' : i < n) : F i = (C.vertex i).val := by
    simp [F, hi.ne', hi'.ne]
  have hn (i : ℕ) (hi : i < n) (hp : 0 < i) : C.vertex i ≠ center h :=
    fun e => hp.ne' (C.vertex_injective hi (by omega) (e.trans hC.symm))
  have proj (i : ℕ) (hi : i < n) : identify h (F i) = C.vertex i := by
    by_cases hi0 : i = 0
    · rw [hi0,hz,hC]
      exact (fiber h).mpr hu
    rw [hm i (by omega) hi, identify_same]
  have inj {i j : ℕ} (hi : i < n) (hj : j < n) (he : F i = F j) : i = j := by
    apply C.vertex_injective hi hj
    rw [←proj _ hi, ←proj _ hj,he]
  have adj (i : ℕ) (hi : i < n) : G.Adj (F i) (F (i+1)) := by
    by_cases hi0 : i = 0
    · rw [hi0, hz, hm 1 (by omega) (by omega)]
      exact h1
    rw [hm i (by omega) hi]
    by_cases hil : i+1 = n
    · rw [hil,hl]
      rwa [show i = n-1 by omega, SimpleGraph.adj_comm]
    rw [hm (i+1) (by omega) (by omega)]
    have he := C.adjacent i hi
    rw [Nat.mod_eq_of_lt (show i+1 < 2^k by omega)] at he
    exact adj_away h (hn _ hi (by omega)) (hn _ (by omega) (by omega)) he
  have huw : u ≠ w := by
    intro e
    have hclose : F n = F 0 := hl.trans (e.symm.trans hz.symm)
    have hadj (i : ℕ) (hi : i < n) : G.Adj (F i) (F ((i+1) % n)) := by
      have he := adj i hi
      rcases (Nat.succ_le_of_lt hi).eq_or_lt with heq | hlt
      · change i+1 = n at heq
        rw [heq, Nat.mod_self]
        rwa [heq,hclose] at he
      · rwa [Nat.mod_eq_of_lt hlt]
    let D : CycleSequence G.Adj n := ⟨hlen,F,inj,hadj⟩
    obtain ⟨x,p,hp,hp'⟩ := D.exists_isCycle
    exact hf ⟨k,x,p,hk,hp,hp'⟩
  have hlast (i : ℕ) (hi : i < n) : F i ≠ F n := by
    intro e
    rw [hl] at e
    by_cases hi0 : i = 0
    · exact huw (hz.symm.trans (hi0 ▸ e))
    exact hn i hi (by omega) ((proj i hi).symm.trans ((congrArg (identify h) e).trans
      ((fiber h).mpr hw)))
  have allinj (i j : ℕ) (hi : i ≤ n) (hj : j ≤ n) (e : F i = F j) : i = j := by
    rcases hi.eq_or_lt with rfl | hi <;> rcases hj.eq_or_lt with rfl | hj
    · rfl
    · exact (hlast j hj e.symm).elim
    · exact (hlast i hi e).elim
    · exact inj hi hj e
  have pth := path_of_sequence n F allinj adj
  rw [hz,hl] at pth
  obtain ⟨p,hp,hp'⟩ := pth
  rcases hu with rfl | rfl <;> rcases hw with rfl | rfl
  · exact (huw rfl).elim
  · exact ⟨p,hp,hp'⟩
  · exact ⟨p.reverse,hp.reverse,p.length_reverse.trans hp'⟩
  · exact (huw rfl).elim

end PairIdentification

open PairIdentification in
/-- An arbitrary distinct pair of vertices with no common degree-three
neighbor is joined by a simple path whose length is a power of two. The
endpoints can be adjacent, and may themselves have degree three. -/
theorem CounterexampleOrderMinimal.dyadic_path_of_common_high {V : Type} [Fintype V]
    {G : SimpleGraph V} [DecidableRel G.Adj] (hmin : CounterexampleOrderMinimal G)
    (hd : 3 ≤ G.minDegree) (hf : ¬ HasDyadicCycle G) {a b : V} (h : a ≠ b)
    (hhigh : ∀ x, G.Adj a x → G.Adj b x → 4 ≤ G.degree x) :
    ∃ (k : ℕ) (p : G.Walk a b), 2 ≤ k ∧ p.IsPath ∧ p.length = 2^k := by
  classical
  let : Nonempty (Remaining b) := ⟨center h⟩
  have hdeg : 3 ≤ (G.map (identify h)).minDegree := by
    apply SimpleGraph.le_minDegree_of_forall_le_degree
    intro w
    by_cases hc : w = center h
    · rw [hc]
      exact center_degree h hd hf
    exact other_degree h hd hhigh w hc
  have hc : HasDyadicCycle (G.map (identify h)) := by
    by_contra hbad
    have hsmall : Fintype.card (Remaining b) < Fintype.card V := by
      apply Fintype.card_lt_of_injective_not_surjective Subtype.val Subtype.val_injective
      intro hs
      obtain ⟨z,e⟩ := hs b
      exact z.property e
    exact hsmall.not_ge (hmin _ _ hdeg hbad)
  obtain ⟨k,C,hk,hC⟩ := rooted h hf hc
  obtain ⟨p,hp,hl⟩ := open_cycle h hf hk C hC
  exact ⟨k,p,hk,hp,hl⟩

/-- At a high-degree vertex, every distinct pair of its neighbors must be
joined by a simple dyadic path. This path may itself visit the vertex. -/
theorem CounterexampleOrderMinimal.dyadic_path_between_neighbors {V : Type} [Fintype V]
    {G : SimpleGraph V} [DecidableRel G.Adj] (hmin : CounterexampleOrderMinimal G)
    (hd : 3 ≤ G.minDegree) (hf : ¬ HasDyadicCycle G) {a b v : V}
    (hv : 4 ≤ G.degree v) (ha : G.Adj v a) (hb : G.Adj v b) (h : a ≠ b) :
    ∃ (k : ℕ) (p : G.Walk a b), 2 ≤ k ∧ p.IsPath ∧ p.length = 2^k := by
  apply hmin.dyadic_path_of_common_high hd hf h
  intro x hax hbx
  rw [commonNeighbor_unique_of_no_dyadic hf h hax hbx ha.symm hb.symm]
  exact hv

/-- The exponent is at least two whenever the pair has no common neighbor. -/
theorem CounterexampleOrderMinimal.dyadic_path_of_no_common {V : Type} [Fintype V]
    {G : SimpleGraph V} [DecidableRel G.Adj] (hmin : CounterexampleOrderMinimal G)
    (hd : 3 ≤ G.minDegree) (hf : ¬ HasDyadicCycle G) {a b : V} (h : a ≠ b)
    (hn : ∀ x, G.Adj a x → ¬ G.Adj b x) :
    ∃ (k : ℕ) (p : G.Walk a b), 2 ≤ k ∧ p.IsPath ∧ p.length = 2^k :=
  hmin.dyadic_path_of_common_high hd hf h (fun x ha hb => (hn x ha hb).elim)

/-- Every pair of distinct vertices in a smallest counterexample is joined
by a simple path of power-of-two length. Here the exponent can be one. -/
theorem CounterexampleOrderMinimal.dyadic_path {V : Type} [Fintype V]
    {G : SimpleGraph V} [DecidableRel G.Adj] (hmin : CounterexampleOrderMinimal G)
    (hd : 3 ≤ G.minDegree) (hf : ¬ HasDyadicCycle G) {a b : V} (h : a ≠ b) :
    ∃ (k : ℕ) (p : G.Walk a b), 1 ≤ k ∧ p.IsPath ∧ p.length = 2^k := by
  by_cases he : ∃ x, G.Adj a x ∧ G.Adj b x
  · obtain ⟨x,ha,hb⟩ := he
    refine ⟨1, .cons ha (.cons hb.symm .nil), le_rfl, ?_, rfl⟩
    simp [SimpleGraph.Walk.isPath_def, ha.ne, hb.ne.symm, h]
  · obtain ⟨k,p,hk,hp,hl⟩ :=
      hmin.dyadic_path_of_no_common hd hf h (fun x ha hb => he ⟨x,ha,hb⟩)
    exact ⟨k,p,by omega,hp,hl⟩

end Erdos64
