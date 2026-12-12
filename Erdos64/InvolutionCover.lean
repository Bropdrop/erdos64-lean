module

public import Erdos64.StarEmbedding

/-!
# A single two-point orbit suffices for involutive K₄ transports

If the normalized labels on 12, 13, 23 are involutive, one two-point
orbit of their ordered product produces a short simple cycle. The actual
local criterion needs only six pairs of edges in an embedded star.
-/

@[expose] public section

namespace Erdos64

variable {S V : Type*} {G : SimpleGraph V} {p q r : S → S}

/-- Both ways of assigning the sheets x, y to the colors i, j give edges. -/
def Matched (G : SimpleGraph V) (φ : Fin 4 × S → V) (i j : Fin 4) (x y : S) : Prop :=
  G.Adj (φ (i,x)) (φ (j,y)) ∧ G.Adj (φ (i,y)) (φ (j,x))

/-- Six sheet transitions above the sequence of edges 12, 13, 23 repeated
twice. Opposite sheets differ. Consecutive sheets need not differ. -/
structure StarHexagon (G : SimpleGraph V) (S : Type*) where
  φ : Fin 4 × S → V
  inj : Function.Injective φ
  star : ∀ (i : Fin 4), i ≠ 0 → ∀ x, G.Adj (φ (0,x)) (φ (i,x))
  a : S
  b : S
  c : S
  d : S
  e : S
  f : S
  ad : a ≠ d
  be : b ≠ e
  cf : c ≠ f
  ab : Matched G φ 1 2 a b
  bc : Matched G φ 1 3 b c
  cd : Matched G φ 2 3 c d
  de : Matched G φ 1 2 d e
  ef : Matched G φ 1 3 e f
  fa : Matched G φ 2 3 f a

namespace StarHexagon

variable (H : StarHexagon G S)

private def color : Fin 4 → Fin 4 := ![0,3,1,2]

private theorem color_inj : Function.Injective color := by decide

/-- Rotate one step and relabel the outer colors accordingly. -/
private def rot : StarHexagon G S where
  φ v := H.φ (color v.1, v.2)
  inj := H.inj.comp (Function.Injective.prodMap color_inj Function.injective_id)
  star i hi x := H.star (color i) (fun he => hi (color_inj (show color i = color 0 from he))) x
  a := H.b
  b := H.c
  c := H.d
  d := H.e
  e := H.f
  f := H.a
  ad := H.be
  be := H.cf
  cf := H.ad.symm
  ab := ⟨H.bc.2.symm, H.bc.1.symm⟩
  bc := ⟨H.cd.2.symm, H.cd.1.symm⟩
  cd := H.de
  de := ⟨H.ef.2.symm, H.ef.1.symm⟩
  ef := ⟨H.fa.2.symm, H.fa.1.symm⟩
  fa := H.ab

private theorem table (v : List (Fin 4 × S))
    (hl : v.length = 4 ∨ v.length = 8 ∨ v.length = 16)
    (hn : v.Nodup)
    (he : ∀ i : Fin v.length, G.Adj (H.φ (v.get i))
      (H.φ (v.get ⟨(i.val + 1) % v.length, Nat.mod_lt _ (by omega)⟩))) :
    ShortCycle G := by
  let C : CycleSequence G.Adj v.length := Translation.sequenceOfFin (by omega)
    (H.φ ∘ v.get) (H.inj.comp (List.nodup_iff_injective_get.mp hn)) he
  obtain ⟨x, w, hw, hlen⟩ := C.exists_isCycle
  exact ⟨x, w, hw, hlen.symm ▸ hl⟩

/-- No repetitions at cyclic distance two unless we already have a C4. -/
private theorem apart (hn : ¬ShortCycle G) : H.a ≠ H.c := by
  intro h
  apply hn
  refine H.table [(0,H.a),(2,H.a),(1,H.b),(3,H.a)] (by simp) (by simp) ?_
  have h1 := H.star 2 (by decide) H.a
  have h2 := H.ab.2.symm
  have h3 := H.bc.1
  rw [← h] at h3
  have h4 := (H.star 3 (by decide) H.a).symm
  intro i
  fin_cases i <;> simp <;> assumption

/-- Stationary steps at cyclic distance two give a C8. -/
private theorem twoStationary (hab : H.a = H.b) (hcd : H.c = H.d) : ShortCycle G := by
  refine H.table [(0,H.a),(2,H.a),(1,H.a),(3,H.d),(2,H.d),(0,H.d),(1,H.d),(3,H.a)]
    (by simp) (by simp [H.ad, H.ad.symm]) ?_
  have h1 := H.star 2 (by decide) H.a
  have h2 := H.ab.2.symm
  have h3 := H.bc.1
  have h4 := H.cd.1.symm
  have h5 := (H.star 2 (by decide) H.d).symm
  have h6 := H.star 1 (by decide) H.d
  have h7 := H.bc.2
  have h8 := (H.star 3 (by decide) H.a).symm
  rw [← hab] at h2
  rw [← hab, hcd] at h3 h7
  rw [hcd] at h4
  intro i
  fin_cases i <;> simp <;> assumption

/-- Opposite stationary steps give two turns of the square 01320. -/
private theorem opposite (hab : H.a = H.b) (hde : H.d = H.e) : ShortCycle G := by
  refine H.table [(0,H.a),(1,H.a),(3,H.c),(2,H.d),(0,H.d),(1,H.d),(3,H.f),(2,H.a)]
    (by simp) (by simp [H.ad, H.ad.symm, H.cf]) ?_
  have h1 := H.star 1 (by decide) H.a
  have h2 := H.bc.1
  have h3 := H.cd.2.symm
  have h4 := (H.star 2 (by decide) H.d).symm
  have h5 := H.star 1 (by decide) H.d
  have h6 := H.ef.1
  have h7 := H.fa.2.symm
  have h8 := (H.star 2 (by decide) H.a).symm
  rw [← hab] at h2
  rw [← hde] at h6
  intro i
  fin_cases i <;> simp <;> assumption

/-- The sixteen entries use sheets abcde, abde, bcea, cdf at colors
0, 1, 2, 3 respectively. The last two steps may be stationary. -/
private theorem sixteen (hn : ¬ShortCycle G) (hab : H.a ≠ H.b)
    (hbc : H.b ≠ H.c) (hcd : H.c ≠ H.d) (hde : H.d ≠ H.e) : False := by
  apply hn
  refine H.table [(0,H.a),(1,H.a),(2,H.b),(0,H.b),(1,H.b),(3,H.c),(0,H.c),(2,H.c),
    (3,H.d),(0,H.d),(1,H.d),(2,H.e),(0,H.e),(1,H.e),(3,H.f),(2,H.a)]
    (by simp) ?_ ?_
  · have hac : H.a ≠ H.c := H.apart hn
    have hbd : H.b ≠ H.d := H.rot.apart hn
    have hce : H.c ≠ H.e := H.rot.rot.apart hn
    have hdf : H.d ≠ H.f := H.rot.rot.rot.apart hn
    have hea : H.e ≠ H.a := H.rot.rot.rot.rot.apart hn
    simp [H.ad, H.be, H.cf, hab, hbc, hcd, hde, hac, hbd, hce, hdf, hea,
      hab.symm, hac.symm, hea.symm]
  · have h1 := H.star 1 (by decide) H.a
    have h2 := H.ab.1
    have h3 := (H.star 2 (by decide) H.b).symm
    have h4 := H.star 1 (by decide) H.b
    have h5 := H.bc.1
    have h6 := (H.star 3 (by decide) H.c).symm
    have h7 := H.star 2 (by decide) H.c
    have h8 := H.cd.1
    have h9 := (H.star 3 (by decide) H.d).symm
    have h10 := H.star 1 (by decide) H.d
    have h11 := H.de.1
    have h12 := (H.star 2 (by decide) H.e).symm
    have h13 := H.star 1 (by decide) H.e
    have h14 := H.ef.1
    have h15 := H.fa.2.symm
    have h16 := (H.star 2 (by decide) H.a).symm
    intro i
    fin_cases i <;> simp <;> assumption

/-- If the first step is stationary, either a second stationary step
gives a shorter cycle or one rotation makes the sixteen entries simple. -/
private theorem moving (hn : ¬ShortCycle G) : H.a ≠ H.b := by
  intro hab
  apply H.rot.sixteen hn
  · exact fun h => H.apart hn (hab.trans h)
  · exact fun h => hn (H.twoStationary hab h)
  · exact fun h => hn (H.opposite hab h)
  · exact fun h => hn (H.rot.rot.rot.rot.twoStationary h hab)

/-- The local six-pair criterion, with no group-action hypothesis. -/
theorem shortCycle (H : StarHexagon G S) : ShortCycle G := by
  by_contra hn
  exact H.sixteen hn (H.moving hn) (H.rot.moving hn)
    (H.rot.rot.moving hn) (H.rot.rot.rot.moving hn)

end StarHexagon

namespace StarEmbedding

variable (E : StarEmbedding G p q r)

private theorem matched {s : S → S} {i j : Fin 4} (hs : Function.Involutive s)
    (edge : ∀ y, G.Adj (E.f (i,y)) (E.f (j,s y))) (x : S) :
    Matched G E.f i j x (s x) :=
  ⟨edge x, by simpa only [hs x] using edge (s x)⟩

/-- A single two-point orbit of the product, with involutive labels. -/
theorem twoCycle (E : StarEmbedding G p q r) (hp : Function.Involutive p) (hq : Function.Involutive q)
    (hr : Function.Involutive r) (x : S) (hne : r (q (p x)) ≠ x)
    (hret : r (q (p (r (q (p x))))) = x) : ShortCycle G := by
  let H : StarHexagon G S := {
    φ := E.f
    inj := E.inj
    star := E.star
    a := x
    b := p x
    c := q (p x)
    d := r (q (p x))
    e := p (r (q (p x)))
    f := q (p (r (q (p x))))
    ad := hne.symm
    be := hp.injective.ne hne.symm
    cf := hq.injective.ne (hp.injective.ne hne.symm)
    ab := E.matched hp E.e12 _
    bc := E.matched hq E.e13 _
    cd := E.matched hr E.e23 _
    de := E.matched hp E.e12 _
    ef := E.matched hq E.e13 _
    fa := by simpa only [hret] using E.matched hr E.e23 (q (p (r (q (p x)))))
  }
  exact H.shortCycle

/-- When the product is the identity, the square 02130 acts by r. -/
theorem identityProduct (E : StarEmbedding G p q r) (hp : Function.Involutive p)
    (hr : Function.Involutive r) (x : S) (ht : ∀ y, r (q (p y)) = y) : ShortCycle G := by
  have e21 (y : S) : G.Adj (E.f (2,y)) (E.f (1,p y)) := by
    simpa only [hp y] using (E.e12 (p y)).symm
  have e13 (y : S) : G.Adj (E.f (1,p y)) (E.f (3,r y)) := by
    have h : q (p y) = r y := (hr _).symm.trans (congrArg r (ht y))
    simpa only [h] using E.e13 (p y)
  by_cases hx : r x = x
  · exact E.square 2 1 3 (by decide) x (p x) (e21 x) (by simpa only [hx] using e13 x)
  exact E.twice 2 1 3 (by decide) x (p x) (r x) (p (r x)) (Ne.symm hx)
    (hp.injective.ne (Ne.symm hx)) (e21 x) (e13 x) (e21 (r x))
    (by simpa only [hr x] using e13 (r x))

/-- In particular the result holds if all three labels and their product
are involutive. This includes the all-reflection case in every action of
a generalized dihedral group. -/
theorem involutions (E : StarEmbedding G p q r) (hp : Function.Involutive p)
    (hq : Function.Involutive q) (hr : Function.Involutive r) (x : S)
    (ht : Function.Involutive (fun y => r (q (p y)))) : ShortCycle G := by
  by_cases h : ∀ y, r (q (p y)) = y
  · exact E.identityProduct hp hr x h
  push Not at h
  obtain ⟨y, hy⟩ := h
  exact E.twoCycle hp hq hr y hy (ht y)

end StarEmbedding

namespace K4Cover

variable {d : ℕ}

/-- In the original graph, involutivity of the three rooted triangle
transports and one two-point orbit of their product suffice. -/
theorem exists_short_cycle_of_twoCycle (σ : Labels d)
    (hp : Function.Involutive (normalized σ 1 2))
    (hq : Function.Involutive (normalized σ 1 3))
    (hr : Function.Involutive (normalized σ 2 3))
    (x : Fin d)
    (hne : normalized σ 2 3 (normalized σ 1 3 (normalized σ 1 2 x)) ≠ x)
    (hret : normalized σ 2 3 (normalized σ 1 3 (normalized σ 1 2
      (normalized σ 2 3 (normalized σ 1 3 (normalized σ 1 2 x))))) = x) :
    ∃ (v : Fin 4 × Fin d) (w : (graph σ).Walk v v),
      w.IsCycle ∧ (w.length = 4 ∨ w.length = 8 ∨ w.length = 16) :=
  (starEmbedding σ id Function.injective_id (normalized σ 1 2) (normalized σ 1 3)
    (normalized σ 2 3) (fun _ => rfl) (fun _ => rfl) (fun _ => rfl)).twoCycle
      hp hq hr x hne hret

/-- Involutivity of the three rooted triangle transports and their product. -/
theorem exists_short_cycle_of_involutions (hd : 0 < d) (σ : Labels d)
    (hp : Function.Involutive (normalized σ 1 2))
    (hq : Function.Involutive (normalized σ 1 3))
    (hr : Function.Involutive (normalized σ 2 3))
    (ht : Function.Involutive
      (fun x => normalized σ 2 3 (normalized σ 1 3 (normalized σ 1 2 x)))) :
    ∃ (v : Fin 4 × Fin d) (w : (graph σ).Walk v v),
      w.IsCycle ∧ (w.length = 4 ∨ w.length = 8 ∨ w.length = 16) :=
  (starEmbedding σ id Function.injective_id (normalized σ 1 2) (normalized σ 1 3)
    (normalized σ 2 3) (fun _ => rfl) (fun _ => rfl) (fun _ => rfl)).involutions
      hp hq hr ⟨0,hd⟩ ht

end K4Cover
end Erdos64
