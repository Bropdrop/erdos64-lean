module

public import Mathlib.Combinatorics.SimpleGraph.Finite
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Data.Finset.Union

/-!
# Simultaneous pruning of a family of faces

The input is a finite family of edge sets in a cubic graph. A face
has at most ten edges and uses zero or two at each vertex. These
hypotheses also allow a face with several connected components.

First reduce all edge multiplicities to at most two. In the resulting
family a repeated turn forces a missing third edge. We charge all
remaining removals to the endpoints of edges missing at that stage.
-/

@[expose] public section
namespace Erdos64

open SimpleGraph Finset

/-- The edges of the host left uncovered by the chosen family. -/
def faceGaps {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V)
    [DecidableRel G.Adj] (F : Finset (Finset (Sym2 V))) : Finset (Sym2 V) :=
  G.edgeFinset.filter (fun e => ∀ f ∈ F, e ∉ f)

/-- The excess above multiplicity two, summed over host edges. -/
def faceExcess {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V)
    [DecidableRel G.Adj] (F : Finset (Finset (Sym2 V))) : ℕ :=
  ∑ e ∈ G.edgeFinset, ((F.filter (fun f => e ∈ f)).card - 2)

/-- Two selected faces never share two incident edges. -/
def uniqueTurns {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V)
    [DecidableRel G.Adj] (F : Finset (Finset (Sym2 V))) : Prop :=
  ∀ f ∈ F, ∀ g ∈ F, f ≠ g → ∀ v,
    ((f ∩ g) ∩ G.incidenceFinset v).card ≤ 1

namespace FaceSelection

variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V}
  [DecidableRel G.Adj] {F : Finset (Finset (Sym2 V))} {f g : Finset (Sym2 V)}

private def valid (G : SimpleGraph V) [DecidableRel G.Adj] (f : Finset (Sym2 V)) : Prop :=
  f ⊆ G.edgeFinset ∧ f.card ≤ 10 ∧ ∀ v,
    (f ∩ G.incidenceFinset v).card = 0 ∨ (f ∩ G.incidenceFinset v).card = 2

private def twice (G : SimpleGraph V) [DecidableRel G.Adj] (F : Finset (Finset (Sym2 V))) : Prop :=
  ∀ e ∈ G.edgeFinset, (F.filter (fun f => e ∈ f)).card ≤ 2

private def repeatAt (G : SimpleGraph V) [DecidableRel G.Adj]
    (F : Finset (Finset (Sym2 V))) (v : V) : Prop :=
  ∃ f ∈ F, ∃ g ∈ F, f ≠ g ∧ 1 < ((f ∩ g) ∩ G.incidenceFinset v).card

/-- Charge only the edges of a deleted face that could become uncovered. -/
private theorem loss {D : Finset (Sym2 V)}
    (sub : D ⊆ f) (retain : ∀ e ∈ D, ∃ g ∈ F, g ≠ f ∧ e ∈ g) :
    (faceGaps G (F.erase f)).card ≤ (faceGaps G F).card + (f.card - D.card) := by
  have incl : faceGaps G (F.erase f) ⊆ faceGaps G F ∪ (f \ D) := by
    intro e he
    obtain ⟨edge, no⟩ := mem_filter.mp he
    apply mem_union.mpr
    by_cases h : e ∈ f
    · right
      refine mem_sdiff.mpr ⟨h, ?_⟩
      intro hd
      obtain ⟨g,hg,ne,eg⟩ := retain e hd
      exact no g (mem_erase.mpr ⟨ne,hg⟩) eg
    · left
      refine mem_filter.mpr ⟨edge, fun g hg eg => ?_⟩
      have ne : g ≠ f := by rintro rfl; exact h eg
      exact no g (mem_erase.mpr ⟨ne,hg⟩) eg
  rw [← card_sdiff_of_subset sub]
  exact (card_le_card incl).trans (card_union_le ..)

private theorem decrease {e : Sym2 V} (he : e ∈ G.edgeFinset)
    (high : 2 < (F.filter (fun f => e ∈ f)).card) (hf : f ∈ F) (ef : e ∈ f) :
    faceExcess G (F.erase f) < faceExcess G F := by
  apply sum_lt_sum
  · intro i _
    rw [filter_erase]
    exact Nat.sub_le_sub_right (card_le_card (erase_subset ..)) _
  · refine ⟨e,he,?_⟩
    rw [filter_erase, card_erase_of_mem (mem_filter.mpr ⟨hf,ef⟩)]
    omega

private theorem erase_twice (cap : twice G F) (f : Finset (Sym2 V)) :
    twice G (F.erase f) := by
  intro e he
  rw [filter_erase]
  exact (card_le_card (erase_subset ..)).trans (cap e he)

/-- At a repeated turn, the two faces use up all available multiplicity
on both edges. Every other face must avoid the vertex. -/
private theorem isolated (cubic : ∀ v, G.degree v = 3)
    (ok : ∀ f ∈ F, valid G f) (cap : twice G F)
    {v : V} (hf : f ∈ F) (hg : g ∈ F) (ne : f ≠ g)
    (rep : 1 < ((f ∩ g) ∩ G.incidenceFinset v).card) :
    (∃ e ∈ faceGaps G F, v ∈ e) ∧ ¬ repeatAt G (F.erase f) v := by
  let S := G.incidenceFinset v
  let D := (f ∩ g) ∩ S
  have ds : D ⊆ S := inter_subset_right
  have sc : S.card = 3 := (G.card_incidenceFinset_eq_degree v).trans (cubic v)
  have df : D ⊆ f ∩ S := inter_subset_inter inter_subset_left Subset.rfl
  have dg : D ⊆ g ∩ S := inter_subset_inter inter_subset_right Subset.rfl
  have fc := (ok f hf).2.2 v
  have gc := (ok g hg).2.2 v
  change (f ∩ S).card = 0 ∨ (f ∩ S).card = 2 at fc
  change (g ∩ S).card = 0 ∨ (g ∩ S).card = 2 at gc
  change 1 < D.card at rep
  have dc : D.card = 2 := by have := card_le_card df; omega
  have df' := eq_of_subset_of_card_le df (by omega)
  have dg' := eq_of_subset_of_card_le dg (by omega)
  have other (t : Finset (Sym2 V)) (ht : t ∈ F) (tf : t ≠ f) (tg : t ≠ g) :
      (t ∩ S).card = 0 := by
    rcases (ok t ht).2.2 v with h | h
    · exact h
    change (t ∩ S).card = 2 at h
    have le := card_le_card (show D ∪ (t ∩ S) ⊆ S from
      union_subset ds inter_subset_right)
    have eq := card_union_add_card_inter D (t ∩ S)
    obtain ⟨e,he⟩ := card_pos.mp (show 0 < (D ∩ (t ∩ S)).card by omega)
    obtain ⟨ed,et⟩ := mem_inter.mp he
    have high := cap e (G.incidenceFinset_subset v (ds ed))
    exact (high.not_gt (two_lt_card.mpr
      ⟨f,mem_filter.mpr ⟨hf,(mem_inter.mp (df ed)).1⟩,
       g,mem_filter.mpr ⟨hg,(mem_inter.mp (dg ed)).1⟩,
       t,mem_filter.mpr ⟨ht,(mem_inter.mp et).1⟩,ne,tf.symm,tg.symm⟩)).elim
  constructor
  · obtain ⟨e,es,ed⟩ := exists_mem_notMem_of_card_lt_card (show D.card < S.card by omega)
    have he := es
    change e ∈ G.incidenceFinset v at he
    rw [G.incidenceFinset_eq_filter v] at he
    obtain ⟨eg,ve⟩ := mem_filter.mp he
    refine ⟨e,mem_filter.mpr ⟨eg,?_⟩,ve⟩
    intro t ht et
    have est := mem_inter.mpr ⟨et,es⟩
    by_cases tf : t = f
    · exact ed (df'.symm ▸ (tf ▸ est))
    by_cases tg : t = g
    · exact ed (dg'.symm ▸ (tg ▸ est))
    exact (card_pos.mpr ⟨e,est⟩).ne' (other t ht tf tg)
  · rintro ⟨p,hp,q,hq,pq,rep'⟩
    have low (t : Finset (Sym2 V)) (ht : t ∈ F.erase f)
        (pos : 1 < (t ∩ S).card) : t = g := by
      by_contra tg
      obtain ⟨tf,mem⟩ := mem_erase.mp ht
      rw [other t mem tf tg] at pos
      omega
    have lp := card_le_card (show (p ∩ q) ∩ S ⊆ p ∩ S from
      inter_subset_inter inter_subset_left Subset.rfl)
    have lq := card_le_card (show (p ∩ q) ∩ S ⊆ q ∩ S from
      inter_subset_inter inter_subset_right Subset.rfl)
    exact pq ((low p hp (lt_of_lt_of_le rep' lp)).trans (low q hq (lt_of_lt_of_le rep' lq)).symm)

/-- First phase. Each deletion drops the excess strictly and leaves
at least one of the deleted face's edges covered. -/
private theorem first_phase (ok : ∀ f ∈ F, valid G f) :
    ∃ T ⊆ F, twice G T ∧
      (faceGaps G T).card ≤ (faceGaps G F).card + 9 * faceExcess G F := by
  induction F using Finset.strongInductionOn with
  | _ F ih =>
    by_cases done : twice G F
    · exact ⟨F,Subset.rfl,done,by omega⟩
    unfold twice at done
    push Not at done
    obtain ⟨e,he,high⟩ := done
    obtain ⟨f,hf,g,hg,ne⟩ := one_lt_card.mp (show 1 < _ from lt_trans (by decide) high)
    obtain ⟨hf,ef⟩ := mem_filter.mp hf
    obtain ⟨hg,eg⟩ := mem_filter.mp hg
    have drop := decrease he high hf ef
    have cost := loss (G := G) (F := F) (singleton_subset_iff.mpr ef)
      (fun i hi => ⟨g,hg,ne.symm,(mem_singleton.mp hi).symm ▸ eg⟩)
    rw [card_singleton] at cost
    have small := (ok f hf).2.1
    obtain ⟨T,sub,cap,bound⟩ := ih (F.erase f) (erase_ssubset hf)
      (fun p hp => ok p (mem_of_mem_erase hp))
    exact ⟨T,sub.trans (erase_subset ..),cap,by omega⟩

/-- Second phase. Keep a fixed reserve of possible centers. Every
deletion permanently retires one center, and the two edges of its
repeated turn still occur on the other participating face. -/
private theorem second_phase (cubic : ∀ v, G.degree v = 3)
    (ok : ∀ f ∈ F, valid G f) (cap : twice G F) (W : Finset V)
    (reserve : ∀ v, repeatAt G F v → v ∈ W) :
    ∃ T ⊆ F, uniqueTurns G T ∧
      (faceGaps G T).card ≤ (faceGaps G F).card + 8 * W.card := by
  induction F using Finset.strongInductionOn generalizing W with
  | _ F ih =>
    by_cases done : uniqueTurns G F
    · exact ⟨F,Subset.rfl,done,by omega⟩
    unfold uniqueTurns at done
    push Not at done
    obtain ⟨f,hf,g,hg,ne,v,rep⟩ := done
    have hv := reserve v ⟨f,hf,g,hg,ne,rep⟩
    have clear := (isolated cubic ok cap hf hg ne rep).2
    have left (u : V) (hu : repeatAt G (F.erase f) u) : u ∈ W.erase v := by
      refine mem_erase.mpr ⟨fun e => clear (e ▸ hu), reserve u ?_⟩
      obtain ⟨p,hp,q,hq,pq,both⟩ := hu
      exact ⟨p,mem_of_mem_erase hp,q,mem_of_mem_erase hq,pq,both⟩
    have cost := loss (G := G) (F := F) (f := f) (D := (f ∩ g) ∩ G.incidenceFinset v)
      (inter_subset_left.trans inter_subset_left)
      (fun e he => ⟨g,hg,ne.symm,(mem_inter.mp (mem_inter.mp he).1).2⟩)
    have small := (ok f hf).2.1
    obtain ⟨T,sub,good,bound⟩ := ih (F.erase f) (erase_ssubset hf)
      (fun p hp => ok p (mem_of_mem_erase hp)) (erase_twice cap f) (W.erase v) left
    have hcard := card_erase_add_one hv
    exact ⟨T,sub.trans (erase_subset ..),good,by omega⟩

/-- The endpoints of initially uncovered edges suffice throughout
the second phase, regardless of any new uncovered edges it creates. -/
private theorem prune_turns (cubic : ∀ v, G.degree v = 3)
    (ok : ∀ f ∈ F, valid G f) (cap : twice G F) :
    ∃ T ⊆ F, uniqueTurns G T ∧
      (faceGaps G T).card ≤ 17 * (faceGaps G F).card := by
  let W := (faceGaps G F).biUnion (fun e => e.toFinset)
  have reserve (v : V) (rep : repeatAt G F v) : v ∈ W := by
    obtain ⟨f,hf,g,hg,ne,both⟩ := rep
    obtain ⟨e,he,ve⟩ := (isolated cubic ok cap hf hg ne both).1
    exact mem_biUnion.mpr ⟨e,he,Sym2.mem_toFinset.mpr ve⟩
  have size : W.card ≤ (faceGaps G F).card * 2 := by
    refine card_biUnion_le.trans (le_of_eq (sum_const_nat ?_))
    intro e he
    exact G.card_toFinset_mem_edgeFinset ⟨e,(mem_filter.mp he).1⟩
  obtain ⟨T,sub,good,bound⟩ := second_phase cubic ok cap W reserve
  exact ⟨T,sub,good,by omega⟩

end FaceSelection

open FaceSelection in
/-- One subselection simultaneously removes all repeated turns with
controlled loss of coverage. There is no initial multiplicity bound. -/
theorem face_selection {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V)
    [DecidableRel G.Adj] (F : Finset (Finset (Sym2 V)))
    (cubic : ∀ v, G.degree v = 3)
    (faces : ∀ f ∈ F, f ⊆ G.edgeFinset ∧ f.card ≤ 10 ∧ ∀ v,
      (f ∩ G.incidenceFinset v).card = 0 ∨ (f ∩ G.incidenceFinset v).card = 2) :
    ∃ T ⊆ F, uniqueTurns G T ∧
      (faceGaps G T).card ≤ 17 * ((faceGaps G F).card + 9 * faceExcess G F) := by
  obtain ⟨R,sub,cap,cost⟩ := first_phase (G := G) (F := F) faces
  obtain ⟨T,sub',clean,bound⟩ := prune_turns cubic (fun f hf => faces f (sub hf)) cap
  exact ⟨T,sub'.trans sub,clean,by omega⟩

/-- Transfer an edge bound for selections with unique turns to an
arbitrary family. The estimate on all such subfamilies is explicit. -/
theorem face_obstruction {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V)
    [DecidableRel G.Adj] (F : Finset (Finset (Sym2 V)))
    (cubic : ∀ v, G.degree v = 3)
    (faces : ∀ f ∈ F, f ⊆ G.edgeFinset ∧ f.card ≤ 10 ∧ ∀ v,
      (f ∩ G.incidenceFinset v).card = 0 ∨ (f ∩ G.incidenceFinset v).card = 2)
    (estimate : ∀ T ⊆ F, uniqueTurns G T → Fintype.card V ≤ 148 * (faceGaps G T).card) :
    Fintype.card V ≤ 2516 * ((faceGaps G F).card + 9 * faceExcess G F) := by
  obtain ⟨T,sub,clean,bound⟩ := face_selection G F cubic faces
  have := estimate T sub clean
  omega

end Erdos64
