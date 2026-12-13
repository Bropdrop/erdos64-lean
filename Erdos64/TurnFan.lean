module

public import Erdos64.PathFan

/-!
# Forced continuations on overlapping segments of a shortest cycle

For girth `P+s` with `0 < s < P`, the arc complementary to an `s`-edge
segment has length `P`. Excluding just cycles of length `2*P` makes one
end of each such segment forced. We show that two consecutive segments
force each other. Neither a degree bound nor a power assumption is needed.
-/

@[expose] public section
namespace Erdos64

open SimpleGraph

namespace TurnFan

variable {V : Type} {G : SimpleGraph V} {a b v : V} {P s i : ℕ} {c : G.Walk v v}

/-- A pair of simple paths of length `P` differing at both ends would
either yield a `2*P`-cycle or use up two girths. -/
private theorem common_end
    (hs : 0 < s) (hlt : s < P)
    (girth : ∀ (x : V) (d : G.Walk x x), d.IsCycle → P + s ≤ d.length)
    (absent : ∀ (x : V) (d : G.Walk x x), d.IsCycle → d.length ≠ 2 * P)
    {p q : G.Walk a b} (hp : p.IsPath) (hq : q.IsPath)
    (lp : p.length = P) (lq : q.length = P) (diff : p.penultimate ≠ q.penultimate) :
    p.snd = q.snd := by
  by_contra bad
  apply absent a (p.append q.reverse)
  · refine isCycle_of_disjoint_paths hp hq (by omega) ?_
    rintro ⟨w, wa, wb, wp, wq⟩
    have := two_girths_of_intersection girth hp hq bad diff wa wb wp wq
    omega
  · rw [Walk.length_append, Walk.length_reverse]
    omega

/-- The given cycle supplies a reference return, including its edge
preceding the displayed segment whenever that segment starts after zero. -/
private theorem reference
    (hs : 0 < s) (hlt : s < P) (hc : c.IsCycle) (lc : c.length = P+s)
    (hi : 0 < i) (hi' : i ≤ P) :
    ∃ p : G.Walk (c.getVert (i+s)) (c.getVert i),
      p.IsPath ∧ p.length = P ∧ p.penultimate = c.getVert (i-1) ∧
      (i < P → p.snd = c.getVert (i+s+1)) := by
  have ht := hc.isPath_take (n := i) (by omega)
  refine ⟨(c.drop (i+s)).append (c.take i), ?_, ?_, ?_, ?_⟩
  · refine (Walk.isPath_append _ _).mpr ⟨hc.isPath_drop (by omega), ht.tail, ?_⟩
    intro w hw hw'
    have hn := ht.support_nodup
    rw [← Walk.cons_tail_support, List.nodup_cons] at hn
    obtain ⟨j,hj,lj⟩ := Walk.mem_support_iff_exists_getVert.mp hw
    obtain ⟨k,hk,lk⟩ := Walk.mem_support_iff_exists_getVert.mp
      ((c.take i).mem_support_iff.mpr (.inr hw'))
    rw [Walk.drop_getVert] at hj
    rw [Walk.take_getVert] at hk
    rw [Walk.drop_length] at lj
    have pos : 1 ≤ i ⊓ k := by
      by_contra h
      rw [show i ⊓ k = 0 by omega, Walk.getVert_zero] at hk
      exact hn.1 (hk.symm ▸ hw')
    have := hc.getVert_injOn
      (by simp only [Set.mem_ofPred_eq]; constructor <;> omega)
      (by simp only [Set.mem_ofPred_eq]; constructor <;> omega)
      (hj.trans hk.symm)
    omega
  · rw [Walk.length_append, Walk.drop_length, Walk.take_length]
    omega
  · unfold Walk.penultimate
    rw [Walk.getVert_append, Walk.length_append, Walk.drop_length, Walk.take_length,
      ite_eq_right (by omega), Walk.take_getVert]
    congr 1
    omega
  · intro h
    unfold Walk.snd
    rw [Walk.getVert_append', Walk.drop_length, ite_eq_left (by omega), Walk.drop_getVert]

/-- Short paths with common ends are unique when their combined length
is below the girth. Allow propositional endpoint equalities. -/
private theorem same_short
    (girth : ∀ (x : V) (d : G.Walk x x), d.IsCycle → P + s ≤ d.length)
    {a' b' : V} {p : G.Walk a b} {q : G.Walk a' b'}
    (hp : p.IsPath) (hq : q.IsPath) (ha : a = a') (hb : b = b')
    (short : p.length + q.length < P + s) :
    p.length = q.length ∧ ∀ j, p.getVert j = q.getVert j := by
  subst a' b'
  by_cases he : p = q
  · subst q
    exact ⟨rfl, fun _ => rfl⟩
  obtain ⟨w, _, _, d, hd, hl⟩ := hp.exists_isCycle_length_le_add_of_ne hq he
  exact (short.not_ge ((girth w d hd).trans hl)).elim

/-- Moving the return one step is safe. Repeating the vertex to be
appended would give two equalities of short paths and hence `P=s`. -/
private theorem safe
    (hs : 0 < s) (hlt : s < P) (hc : c.IsCycle) (lc : c.length = P+s)
    (girth : ∀ (x : V) (d : G.Walk x x), d.IsCycle → P + s ≤ d.length)
    (hi : i < P) {p : G.Walk (c.getVert (i+s)) (c.getVert i)}
    (hp : p.IsPath) (lp : p.length = P) :
    c.getVert (i+1) ∉ (p.drop 1).support := by
  intro hw
  obtain ⟨j,hj,lj⟩ := Walk.mem_support_iff_exists_getVert.mp hw
  rw [Walk.drop_getVert] at hj
  rw [Walk.drop_length] at lj
  have e := c.adj_getVert_succ (i := i) (by omega)
  have h₁ := (same_short girth (hp.drop (1+j)) e.symm.isPath_toWalk hj rfl
    (by simp only [Walk.drop_length, Adj.length_toWalk]; omega)).1
  rw [Walk.drop_length, Adj.length_toWalk] at h₁
  have left := (hc.isPath_take (n := i+s) (by omega)).drop (i+1)
  have h₂ := (same_short girth (hp.take (1+j)) left.reverse rfl
    (hj.trans (by simp [show i+1 ≤ i+s by omega]))
    (by simp only [Walk.take_length, Walk.length_reverse, Walk.drop_length]; omega)).1
  rw [Walk.take_length, Walk.length_reverse, Walk.drop_length, Walk.take_length] at h₂
  omega

private def LeftFixed (c : G.Walk v v) (P s i : ℕ) : Prop :=
  ∀ p : G.Walk (c.getVert (i+s)) (c.getVert i),
    p.IsPath → p.length = P → p.penultimate = c.getVert (i-1)

private def RightFixed (c : G.Walk v v) (P s i : ℕ) : Prop :=
  ∀ p : G.Walk (c.getVert (i+s)) (c.getVert i),
    p.IsPath → p.length = P → p.snd = c.getVert (i+s+1)

/-- Two penultimate vertices force one simultaneous initial edge. -/
private theorem fixed_snd
    (hs : 0 < s) (hlt : s < P) (hc : c.IsCycle) (lc : c.length = P+s)
    (girth : ∀ (x : V) (d : G.Walk x x), d.IsCycle → P + s ≤ d.length)
    (absent : ∀ (x : V) (d : G.Walk x x), d.IsCycle → d.length ≠ 2 * P)
    (hi : 0 < i) (hi' : i ≤ P) (hL : ¬ LeftFixed c P s i)
    {p q : G.Walk (c.getVert (i+s)) (c.getVert i)}
    (hp : p.IsPath) (lp : p.length = P) (hq : q.IsPath) (lq : q.length = P) :
    p.snd = q.snd := by
  obtain ⟨r,hr,lr,hprev,_⟩ := reference hs hlt hc lc hi hi'
  unfold LeftFixed at hL
  push Not at hL
  obtain ⟨t,ht,lt,diff⟩ := hL
  have hd : t.penultimate ≠ r.penultimate := by rwa [hprev]
  have htr := common_end hs hlt girth absent ht hr lt lr hd
  have aux (u : G.Walk (c.getVert (i+s)) (c.getVert i))
      (hu : u.IsPath) (lu : u.length = P) : u.snd = r.snd := by
    by_cases h : u.penultimate = r.penultimate
    · exact (common_end hs hlt girth absent hu ht lu lt (by rwa [h, ne_comm])).trans htr
    · exact common_end hs hlt girth absent hu hr lu lr h
  exact (aux p hp lp).trans (aux q hq lq).symm

private theorem forced
    (hs : 0 < s) (hlt : s < P) (hc : c.IsCycle) (lc : c.length = P+s)
    (girth : ∀ (x : V) (d : G.Walk x x), d.IsCycle → P + s ≤ d.length)
    (absent : ∀ (x : V) (d : G.Walk x x), d.IsCycle → d.length ≠ 2 * P)
    (hi : 0 < i) (hi' : i < P) (hL : ¬ LeftFixed c P s i) :
    RightFixed c P s i := by
  obtain ⟨r,hr,lr,_,next⟩ := reference hs hlt hc lc hi hi'.le
  intro p hp lp
  exact (fixed_snd hs hlt hc lc girth absent hi hi'.le hL hp lp hr lr).trans (next hi')

/-- Remove the forced first edge and append the first edge of the segment.
The old vertices slide to their new indices. -/
private theorem shift
    (hs : 0 < s) (hlt : s < P) (hc : c.IsCycle) (lc : c.length = P+s)
    (girth : ∀ (x : V) (d : G.Walk x x), d.IsCycle → P + s ≤ d.length)
    (hi : i < P) (hR : RightFixed c P s i)
    {p : G.Walk (c.getVert (i+s)) (c.getVert i)}
    (hp : p.IsPath) (lp : p.length = P) :
    ∃ q : G.Walk (c.getVert (i+1+s)) (c.getVert (i+1)),
      q.IsPath ∧ q.length = P ∧ ∀ j < P, q.getVert j = p.getVert (1+j) := by
  have first : p.getVert 1 = c.getVert (i+1+s) := by
    rw [show i+1+s = i+s+1 by omega]
    exact hR p hp lp
  have e := c.adj_getVert_succ (i := i) (by omega)
  refine ⟨((p.drop 1).concat e).copy first rfl, ?_, ?_, ?_⟩
  · rw [Walk.isPath_copy]
    exact (hp.drop 1).concat (safe hs hlt hc lc girth hi hp lp) e
  · rw [Walk.length_copy, Walk.length_concat, Walk.drop_length]
    omega
  · intro j hj
    rw [Walk.getVert_copy, Walk.concat_eq_append, Walk.getVert_append',
      Walk.drop_length, ite_eq_left (by omega), Walk.drop_getVert]

/-- A run of successive left branchings cannot extend beyond
`⌊(P-s)/2⌋` segments. A disagreement at the penultimate vertex
moves one place back at each step. -/
private theorem no_run
    (hs : 0 < s) (hlt : s < P) (hc : c.IsCycle) (lc : c.length = P+s)
    (girth : ∀ (x : V) (d : G.Walk x x), d.IsCycle → P + s ≤ d.length)
    (absent : ∀ (x : V) (d : G.Walk x x), d.IsCycle → d.length ≠ 2 * P)
    (hi : 0 < i) (hi' : i + (P-s)/2 ≤ P)
    (run : ∀ j ≤ (P-s)/2, ¬ LeftFixed c P s (i+j)) : False := by
  let d := (P-s)/2
  have move (j : ℕ) (hj : j ≤ d) :
      ∃ p q : G.Walk (c.getVert (i+j+s)) (c.getVert (i+j)),
      p.IsPath ∧ p.length = P ∧ q.IsPath ∧ q.length = P ∧
        p.getVert (P-j) = q.getVert (P-j) ∧
        p.getVert (P-j-1) ≠ q.getVert (P-j-1) := by
    induction j with
    | zero =>
      obtain ⟨r,hr,lr,hprev,_⟩ := reference hs hlt hc lc hi (by omega)
      have hL := run 0 hj
      unfold LeftFixed at hL
      push Not at hL
      obtain ⟨p,hp,lp,diff⟩ := hL
      refine ⟨p,r,hp,lp,hr,lr,?_,?_⟩
      · rw [Nat.sub_zero, ← lp, Walk.getVert_length, lp, ← lr, Walk.getVert_length]
      · unfold Walk.penultimate at hprev diff
        rw [lp] at diff
        rw [lr] at hprev
        rw [Nat.sub_zero, hprev]
        exact diff
    | succ j ih =>
      obtain ⟨p,q,hp,lp,hq,lq,e,n⟩ := ih (by omega)
      have bound : i+j < P := by dsimp [d] at hj; omega
      have hR := forced hs hlt hc lc girth absent (by omega) bound (run j (by omega))
      obtain ⟨p',hp',lp',ep⟩ := shift hs hlt hc lc girth bound hR hp lp
      obtain ⟨q',hq',lq',eq⟩ := shift hs hlt hc lc girth bound hR hq lq
      rw [show i+j.succ = i+j+1 by omega]
      refine ⟨p',q',hp',lp',hq',lq',?_,?_⟩
      · rw [ep _ (by omega), eq _ (by omega), show 1+(P-j.succ) = P-j by omega]
        exact e
      · dsimp [d] at hj
        rw [ep _ (by omega), eq _ (by omega), show 1+(P-j.succ-1) = P-j-1 by omega]
        exact n
  obtain ⟨p,q,hp,lp,hq,lq,e,n⟩ := move d le_rfl
  have start := fixed_snd hs hlt hc lc girth absent (by omega) hi' (run d le_rfl) hp lp hq lq
  have eq := same_short girth ((hp.take (P-d)).drop 1) ((hq.take (P-d)).drop 1)
    (by rw [Walk.take_getVert, Walk.take_getVert, inf_eq_right.mpr (by dsimp [d]; omega)]
        exact start)
    e (by simp only [Walk.drop_length, Walk.take_length]; dsimp [d]; omega)
  have last := eq.2 (P-d-2)
  rw [Walk.drop_getVert, Walk.drop_getVert, Walk.take_getVert, Walk.take_getVert,
    show 1+(P-d-2) = P-d-1 by dsimp [d]; omega, inf_eq_right.mpr (by omega)] at last
  exact n last

/-- In the absence of a mutually forcing pair, left branching would
continue all the way to the end of the range under consideration. -/
private theorem left_of_none
    (hs : 0 < s) (hlt : s < P) (hc : c.IsCycle) (lc : c.length = P+s)
    (girth : ∀ (x : V) (d : G.Walk x x), d.IsCycle → P + s ≤ d.length)
    (absent : ∀ (x : V) (d : G.Walk x x), d.IsCycle → d.length ≠ 2 * P)
    (none : ∀ j < P, RightFixed c P s j → ¬ LeftFixed c P s (j+1))
    (hi : 0 < i) (hi' : i + (P-s)/2 ≤ P) :
    LeftFixed c P s i := by
  by_contra bad
  apply no_run hs hlt hc lc girth absent hi hi'
  intro j hj
  induction j with
  | zero => exact bad
  | succ j ih =>
    rw [show i+j.succ = i+j+1 by omega]
    exact none (i+j) (by omega) (forced hs hlt hc lc girth absent
      (by omega) (by omega) (ih (by omega)))

end TurnFan

open TurnFan

/-- Suppose `c` is a girth cycle of length `P+s`, where `0 < s < P`,
and no cycle has length `2*P`. In some orientation of `c`, two successive
length-`s` segments force each other. Every length-`P` simple return for
the first segment must start along the final edge of the second. Every
such return for the second must finish along the first edge of the first. -/
theorem forced_overlap {V : Type} (G : SimpleGraph V) (P s : ℕ)
    (hs : 0 < s) (hlt : s < P)
    (girth : ∀ (v : V) (w : G.Walk v v), w.IsCycle → P + s ≤ w.length)
    (absent : ∀ (v : V) (w : G.Walk v v), w.IsCycle → w.length ≠ 2 * P)
    (v : V) (c : G.Walk v v) (hc : c.IsCycle) (lc : c.length = P + s) :
    ∃ w : G.Walk v v, (w = c ∨ w = c.reverse) ∧
      ∃ i : ℕ, i < P ∧
        (∀ p : G.Walk (w.getVert (i+s)) (w.getVert i),
          p.IsPath → p.length = P → p.snd = w.getVert (i+s+1)) ∧
        (∀ p : G.Walk (w.getVert (i+1+s)) (w.getVert (i+1)),
          p.IsPath → p.length = P → p.penultimate = w.getVert i) := by
  by_contra bad
  have none (w : G.Walk v v) (hw : w = c ∨ w = c.reverse) (j : ℕ) (hj : j < P)
      (hr : RightFixed w P s j) (hl : LeftFixed w P s (j+1)) : False :=
    bad ⟨w,hw,j,hj,hr,hl⟩
  let m := P / 2
  -- The reverse segment at P-m is the forward segment at m. If no
  -- overlap is forced, the run bound forces it to the right.
  have rev := left_of_none hs hlt hc.reverse (by rwa [Walk.length_reverse])
    girth absent (none _ (.inr rfl)) (i := P-m) (by dsimp [m]; omega) (by dsimp [m]; omega)
  have right : RightFixed c P s m := by
    intro p hp lp
    have fromEq : c.getVert m = c.reverse.getVert (P-m+s) := by
      rw [Walk.getVert_reverse, lc]
      congr 1
      dsimp [m]
      omega
    have toEq : c.getVert (m+s) = c.reverse.getVert (P-m) := by
      rw [Walk.getVert_reverse, lc]
      congr 1
      dsimp [m]
      omega
    have h := rev (p.reverse.copy fromEq toEq) (by simpa using hp) (by simpa using lp)
    have hp' : (p.reverse.copy fromEq toEq).penultimate = p.reverse.penultimate := by
      simp only [Walk.penultimate, Walk.getVert_copy, Walk.length_copy]
    rw [hp', Walk.penultimate_reverse, Walk.getVert_reverse, lc,
      show P+s-(P-m-1) = m+s+1 by dsimp [m]; omega] at h
    exact h
  apply none c (.inl rfl) m (by dsimp [m]; omega) right
  exact left_of_none hs hlt hc lc girth absent (none _ (.inl rfl))
    (by omega) (by dsimp [m]; omega)

end Erdos64
