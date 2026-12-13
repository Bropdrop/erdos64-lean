module

public import Erdos64.ContactStar

/-!
# Two power-length paths with different exits at both ends

Replace two distinct vertices by a single contact vertex. The one unit
of degree deficit pays for their shared neighbor, or for omitting one
chosen incidence if there is no shared neighbor. Opening a forced cycle
then gives a path avoiding a prescribed exit at both ends.
-/

@[expose] public section
namespace Erdos64

open SimpleGraph Finset

namespace JointExit

variable {V : Type} {G : SimpleGraph V} {a b z : V}

private abbrev outside (a b : V) : Set V := {x | x ≠ a ∧ x ≠ b}

section Counts

variable [Fintype V] [DecidableEq V] [DecidableRel G.Adj]

private theorem size (h : a ≠ b) :
    Fintype.card (outside a b) + 2 ≤ Fintype.card V := by
  have eq : univ.filter (fun x : V => x ≠ a ∧ x ≠ b) = (univ.erase a).erase b := by
    ext x
    simp [and_comm]
  change Fintype.card {x : V // x ≠ a ∧ x ≠ b} + 2 ≤ _
  rw [Fintype.card_subtype, eq]
  have hb : b ∈ (univ : Finset V).erase a := mem_erase.mpr ⟨h.symm, mem_univ _⟩
  have ha := card_erase_add_one (mem_univ a)
  have he := card_erase_add_one hb
  rw [card_univ] at ha
  omega

/-- At least two edges from each endpoint survive as incidences with
the exterior, even if the endpoints themselves were adjacent. -/
private theorem count (hd : 3 ≤ G.minDegree) (u v : V)
    (pair : (u = a ∧ v = b) ∨ (u = b ∧ v = a)) :
    2 ≤ ∑ x : outside a b, if G.Adj u x.val then 1 else (0 : ℕ) := by
  let T := univ.filter (fun x : outside a b => G.Adj u x.val)
  have eq : T.image Subtype.val = (G.neighborFinset u).erase v := by
    ext x
    simp only [T, mem_image, mem_filter, mem_univ, true_and, mem_erase, mem_neighborFinset]
    constructor
    · rintro ⟨w,hw,rfl⟩
      exact ⟨by have h : w.val ≠ a ∧ w.val ≠ b := w.property; grind, hw⟩
    · rintro ⟨hv, hx⟩
      have hu := hx.ne.symm
      exact ⟨⟨x, show x ≠ a ∧ x ≠ b by grind⟩, hx, rfl⟩
  have he := congrArg Finset.card eq
  rw [card_image_of_injective _ Subtype.val_injective] at he
  have hp := pred_card_le_card_erase (s := G.neighborFinset u) (a := v)
  rw [card_neighborFinset_eq_degree] at hp
  have hu := hd.trans (G.minDegree_le_degree u)
  rw [sum_boole, Nat.cast_id]
  change 2 ≤ T.card
  omega

private theorem degree (h : a ≠ b) (x : outside a b) :
    G.degree x.val ≤ (G.induce (outside a b)).degree x +
      ((if G.Adj a x.val then 1 else 0) + (if G.Adj b x.val then 1 else 0)) := by
  let H := G.induce (outside a b)
  have eq : (H.neighborFinset x).image Subtype.val =
      ((G.neighborFinset x.val).erase a).erase b := by
    ext y
    rw [mem_image, mem_erase, mem_erase, mem_neighborFinset]
    constructor
    · rintro ⟨w,hw,rfl⟩
      exact ⟨w.property.2, w.property.1, (H.mem_neighborFinset ..).mp hw⟩
    · rintro ⟨hb,ha,hy⟩
      exact ⟨⟨y,ha,hb⟩, (H.mem_neighborFinset ..).mpr hy,rfl⟩
  have he := congrArg Finset.card eq
  rw [card_image_of_injective _ Subtype.val_injective, H.card_neighborFinset_eq_degree,
    card_erase_eq_ite, card_erase_eq_ite] at he
  simp only [mem_erase, G.mem_neighborFinset,
    G.card_neighborFinset_eq_degree, G.adj_comm x.val a, G.adj_comm x.val b] at he
  change G.degree x.val ≤ H.degree x + _
  by_cases ha : G.Adj a x.val <;> by_cases hb : G.Adj b x.val <;>
    simp only [ha,hb,h.symm,ne_eq,not_false_eq_true,true_and,↓reduceIte] at he ⊢ <;> omega

/-- Keep a shared neighbor, but omit a lone incidence at z. -/
private def contacts (G : SimpleGraph V) [DecidableRel G.Adj] (a b z : V) :
    Finset (outside a b) :=
  univ.filter (fun x => (x.val ≠ z ∧ (G.Adj a x.val ∨ G.Adj b x.val)) ∨
    (G.Adj a x.val ∧ G.Adj b x.val))

private theorem membership {x : outside a b} :
    x ∈ contacts G a b z ↔ (x.val ≠ z ∧ (G.Adj a x.val ∨ G.Adj b x.val)) ∨
        (G.Adj a x.val ∧ G.Adj b x.val) := by
  simp [contacts]

/-- The deficit at the new root vanishes and every other unit of
deficit is concentrated at z. -/
private theorem budget (h : a ≠ b) (hd : 3 ≤ G.minDegree)
    (only : ∀ x, G.Adj a x → G.Adj b x → x = z) :
    (∑ x : outside a b, (3 - ((G.induce (outside a b)).degree x +
      if x ∈ contacts G a b z then 1 else 0))) + (3 - (contacts G a b z).card) ≤ 1 := by
  let S := contacts G a b z
  have loss (x : outside a b) :
      (if G.Adj a x.val then 1 else 0) + (if G.Adj b x.val then 1 else 0) ≤
        (if x ∈ S then 1 else 0) + (if x.val = z then 1 else 0) := by
    have hm : x ∈ S ↔ _ := membership
    have ho := only x.val
    grind
  have one : (∑ x : outside a b, if x.val = z then 1 else (0 : ℕ)) ≤ 1 := by
    rw [sum_boole, Nat.cast_id]
    exact card_le_one.mpr fun _ hx _ hy =>
      Subtype.ext ((mem_filter.mp hx).2.trans (mem_filter.mp hy).2.symm)
  have root : 3 ≤ S.card := by
    have ht := Finset.sum_le_sum (s := univ) (fun x _ => loss x)
    rw [sum_add_distrib, sum_add_distrib, sum_boole (fun x => x ∈ S),
      Nat.cast_id, show univ.filter (fun x => x ∈ S) = S by ext; simp] at ht
    have ha := count (a := a) (b := b) hd a b (.inl ⟨rfl,rfl⟩)
    have hb := count (a := a) (b := b) hd b a (.inr ⟨rfl,rfl⟩)
    omega
  rw [Nat.sub_eq_zero_of_le root, add_zero]
  refine le_trans (Finset.sum_le_sum ?_) one
  intro x _
  have he := degree (G := G) h x
  have hl := loss x
  have hu := hd.trans (G.minDegree_le_degree x.val)
  dsimp only [S] at hl
  omega

end Counts

/-- A contact path cannot have both ends incident to the same removed
vertex. Reattaching that vertex gives a simple dyadic cycle. -/
private theorem different {x y u : V} {k : ℕ} {p : G.Walk x y}
    (free : ¬ HasDyadicCycle G) (hk : 2 ≤ k) (hp : p.IsPath)
    (len : p.length + 2 = 2^k) (away : u ∉ p.support)
    (a₁ : G.Adj u x) (a₂ : G.Adj u y) : False := by
  refine free ⟨k, u, .cons a₁ (p.concat a₂.symm), hk, ?_, ?_⟩
  · rw [Walk.isCycle_iff_isPath_tail_and_le_length, Walk.length_cons, Walk.length_concat]
    simp only [Walk.tail_cons, Walk.getVert_cons_succ, Walk.isPath_copy]
    have := Nat.pow_le_pow_right (by decide : 0 < 2) hk
    exact ⟨hp.concat away _, by omega⟩
  · rw [Walk.length_cons, Walk.length_concat]
    exact len

private theorem attach {x y : V} {k : ℕ} {p : G.Walk x y} (h : a ≠ b)
    (hp : p.IsPath) (len : p.length + 2 = 2^k) (ha : a ∉ p.support) (hb : b ∉ p.support)
    (ax : G.Adj a x) (by' : G.Adj b y) (xz : x ≠ z) (yz : y ≠ z) :
    ∃ q : G.Walk a b, q.IsPath ∧ q.length = 2^k ∧ q.snd ≠ z ∧ q.penultimate ≠ z := by
  refine ⟨.cons ax (p.concat by'.symm), ?_, ?_, ?_, ?_⟩
  · apply (hp.concat hb _).cons
    simp [Walk.support_concat,ha,h]
  · rw [Walk.length_cons, Walk.length_concat]
    exact len
  · rwa [Walk.snd_cons]
  · rw [Walk.penultimate_cons_of_not_nil _ _ (by simp [Walk.not_nil_iff_lt_length]),
      Walk.penultimate_concat]
    exact yz

/-- A prescribed common neighbor must be retained during replacement.
Its incidence still cannot appear in the opened cycle. -/
private theorem skip [Fintype V] [DecidableRel G.Adj]
    (h : a ≠ b) (hd : 3 ≤ G.minDegree) (free : ¬ HasDyadicCycle G)
    (small : OneDeficitBound (Fintype.card V))
    (only : ∀ x, G.Adj a x → G.Adj b x → x = z) :
    ∃ (k : ℕ) (q : G.Walk a b), 2 ≤ k ∧ q.IsPath ∧ q.length = 2^k ∧
      q.snd ≠ z ∧ q.penultimate ≠ z := by
  classical
  let H := G.induce (outside a b)
  let f := (Embedding.induce (G := G) (outside a b)).toHom
  have inj : Function.Injective f := Subtype.val_injective
  have hf : ¬ HasDyadicCycle H := by
    rintro ⟨k,x,p,hk,hp,hl⟩
    exact free ⟨k,_,p.map f,hk,hp.map inj,(Walk.length_map f p).trans hl⟩
  have bound : OneDeficitBound (Fintype.card (outside a b) + 2) := by
    intro U _ _ L _ hs
    exact small U L (lt_of_lt_of_le hs (size h))
  obtain ⟨k,x,y,w,hk,ix,iy,_,hw,hl⟩ :=
    contact_star_path H (contacts G a b z) hf bound (budget h hd only)
  let p : G.Walk x.val y.val := w.map f
  have hp : p.IsPath := hw.map inj
  have len : p.length + 2 = 2^k := by rwa [show p.length = w.length from Walk.length_map f w]
  have away (u : V) (hu : u = a ∨ u = b) : u ∉ p.support := by
    intro hm
    rw [show p.support = w.support.map f from Walk.support_map f w, List.mem_map] at hm
    obtain ⟨v,_,rfl⟩ := hm
    exact hu.elim v.property.1 v.property.2
  have ha := away a (.inl rfl)
  have hb := away b (.inr rfl)
  have sameA := different free hk hp len ha
  have sameB := different free hk hp len hb
  rw [membership] at ix iy
  have cases : x.val ≠ z ∧ y.val ≠ z ∧
      ((G.Adj a x.val ∧ G.Adj b y.val) ∨ (G.Adj a y.val ∧ G.Adj b x.val)) := by grind
  obtain ⟨xz,yz,xy⟩ := cases
  suffices ∃ q : G.Walk a b, q.IsPath ∧ q.length = 2^k ∧ q.snd ≠ z ∧ q.penultimate ≠ z by
    obtain ⟨q,hq⟩ := this
    exact ⟨k,q,hk,hq⟩
  rcases xy with ⟨ax,by'⟩ | ⟨ay,bx⟩
  · exact attach h hp len ha hb ax by' xz yz
  · exact attach h hp.reverse (by rwa [Walk.length_reverse]) (by simpa using ha)
      (by simpa using hb) ay bx yz xz

end JointExit

open JointExit in
/-- In a graph of minimum degree three with no dyadic cycle in which
every smaller nonempty graph of total deficit at most one has a dyadic
cycle, each distinct pair admits two simple power-length paths that
differ at both ends. The shorter power can be two for a pair with a
common neighbor. No girth or upper degree hypothesis is required. -/
theorem joint_exit {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (hd : 3 ≤ G.minDegree) (free : ¬ HasDyadicCycle G)
    (small : OneDeficitBound (Fintype.card V)) (a b : V) (h : a ≠ b) :
    ∃ (k l : ℕ) (p q : G.Walk a b), 2 ≤ k ∧ 1 ≤ l ∧
      p.IsPath ∧ q.IsPath ∧ p.length = 2^k ∧ q.length = 2^l ∧
      p.snd ≠ q.snd ∧ p.penultimate ≠ q.penultimate := by
  by_cases common : ∃ z, G.Adj a z ∧ G.Adj b z
  · obtain ⟨z,az,bz⟩ := common
    obtain ⟨k,p,hk,hp,lp,left,right⟩ := skip h hd free small (z := z)
      (fun _ ax bx => commonNeighbor_unique_of_no_dyadic free h ax bx az bz)
    refine ⟨k,1,p,.cons az (.cons bz.symm .nil),hk,le_rfl,hp,?_,lp,rfl,left,?_⟩
    · simp [Walk.isPath_def, az.ne, bz.ne.symm, h]
    · simpa using right
  · have only (z x : V) (ax : G.Adj a x) (bx : G.Adj b x) : x = z :=
      (common ⟨x,ax,bx⟩).elim
    obtain ⟨k,p,hk,hp,lp,_,_⟩ := skip h hd free small (only a)
    obtain ⟨l,q,hl,hq,lq,left,_⟩ := skip h hd free small (only p.snd)
    by_cases hq' : q.penultimate = p.penultimate
    · obtain ⟨m,r,hm,hr,lr,_,right⟩ := skip h hd free small (only p.penultimate)
      by_cases hr' : r.snd = p.snd
      · exact ⟨l,m,q,r,hl,by omega,hq,hr,lq,lr,by rwa [hr'],by rwa [hq',ne_comm]⟩
      · exact ⟨k,m,p,r,hk,by omega,hp,hr,lp,lr,Ne.symm hr',right.symm⟩
    · exact ⟨k,l,p,q,hk,by omega,hp,hq,lp,lq,left.symm,Ne.symm hq'⟩

end Erdos64
