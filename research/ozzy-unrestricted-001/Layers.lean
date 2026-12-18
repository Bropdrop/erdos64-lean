import OrdinaryEG.Ear

/-! A cycle from aligned paths. R indexes the interiors of paths, numbered
from zero through n inclusive. The two tracks may splice different paths. -/
namespace OzzyLayers
open SimpleGraph

variable {V : Type*} {G : SimpleGraph V} {R : (ℕ → V) → Prop} {n : ℕ}

def AtLayer (R : (ℕ → V) → Prop) (i : ℕ) (a : V) : Prop :=
  ∃ p, R p ∧ p i = a

def Track (G : SimpleGraph V) (R : (ℕ → V) → Prop) (n : ℕ) (f : ℕ → V) : Prop :=
  (∀ i ≤ n, AtLayer R i (f i)) ∧ ∀ i < n, G.Adj (f i) (f (i+1))

private lemma extend {s : V → V}
    (successor : ∀ a, AtLayer R n a → AtLayer R (n+1) (s a) ∧ G.Adj a (s a))
    {f : ℕ → V} (hf : Track G R n f) :
    Track G R (n+1) (fun i => if i = n+1 then s (f n) else f i) := by
  have last := successor (f n) (hf.1 n le_rfl)
  constructor
  · intro i hi
    dsimp only
    split
    · subst i
      exact last.1
    · exact hf.1 i (by omega)
  · intro i hi
    by_cases eq : i = n
    · subst i
      simpa using last.2
    · simp only [show i ≠ n+1 by omega, show i+1 ≠ n+1 by omega, ite_false]
      exact hf.2 i (by omega)

private lemma pair {C : V → V}
    (wide : ∃ f g, R f ∧ R g ∧ f n ≠ g n)
    (ends : ∃ f g, R f ∧ R g ∧ C (f (n+1)) ≠ C (g (n+1))) :
    ∃ f g, R f ∧ R g ∧ f n ≠ g n ∧ C (f (n+1)) ≠ C (g (n+1)) := by
  obtain ⟨f,g,hf,hg,d⟩ := ends
  by_cases same : f n = g n
  · obtain ⟨u,v,hu,hv,uv⟩ := wide
    have aux : ∃ w, R w ∧ w n ≠ f n := by
      by_cases a : u n = f n
      · exact ⟨v,hv,fun h => uv (a.trans h.symm)⟩
      · exact ⟨u,hu,a⟩
    obtain ⟨w,hw,ne⟩ := aux
    by_cases c : C (w (n+1)) = C (f (n+1))
    · exact ⟨w,g,hw,hg,fun h => ne (h.trans same.symm),fun e => d (c.symm.trans e)⟩
    · exact ⟨w,f,hw,hf,ne,c⟩
  · exact ⟨f,g,hf,hg,same,d⟩

/-- If each layer admits two values, we can route two tracks with
different values in every layer and different final colors. -/
theorem tracks (adj : ∀ p, R p → ∀ i < n, G.Adj (p i) (p (i+1)))
    (wide : ∀ i ≤ n, ∃ f g, R f ∧ R g ∧ f i ≠ g i)
    (C : V → V) (ends : ∃ f g, R f ∧ R g ∧ C (f n) ≠ C (g n)) :
    ∃ f g, Track G R n f ∧ Track G R n g ∧
      (∀ i ≤ n, f i ≠ g i) ∧ C (f n) ≠ C (g n) := by
  classical
  induction n generalizing C with
  | zero =>
    obtain ⟨f,g,hf,hg,ne⟩ := ends
    exact ⟨f,g,⟨fun i _ => ⟨f,hf,rfl⟩,adj f hf⟩,
      ⟨fun i _ => ⟨g,hg,rfl⟩,adj g hg⟩,
      fun i hi => by have : i = 0 := by omega
                     subst i
                     exact fun e => ne (congrArg C e),ne⟩
  | succ n ih =>
    obtain ⟨u,v,hu,hv,uv,d⟩ := pair (wide n (by omega)) ends
    have pick : ∀ a : V, ∃ b : V,
        (AtLayer R n a → AtLayer R (n+1) b ∧ G.Adj a b) ∧
        (a = u n → b = u (n+1)) ∧ (a = v n → b = v (n+1)) := by
      intro a
      by_cases e : a = u n
      · subst a
        exact ⟨u (n+1), fun _ => ⟨⟨u,hu,rfl⟩,adj u hu n (Nat.lt_succ_self _)⟩,
          fun _ => rfl,fun h => (uv h).elim⟩
      by_cases e' : a = v n
      · subst a
        exact ⟨v (n+1), fun _ => ⟨⟨v,hv,rfl⟩,adj v hv n (Nat.lt_succ_self _)⟩,
          fun h => (e h).elim,fun _ => rfl⟩
      by_cases act : AtLayer R n a
      · obtain ⟨w,hw,rfl⟩ := act
        exact ⟨w (n+1), fun _ => ⟨⟨w,hw,rfl⟩,adj w hw n (Nat.lt_succ_self _)⟩,
          fun h => (e h).elim,fun h => (e' h).elim⟩
      exact ⟨a,fun h => (act h).elim,fun h => (e h).elim,fun h => (e' h).elim⟩
    choose s hs using pick
    have diff : C (s (u n)) ≠ C (s (v n)) := by
      rwa [(hs _).2.1 rfl, (hs _).2.2 rfl]
    obtain ⟨f,g,hf,hg,sep,last⟩ :=
      ih (fun p hp i hi => adj p hp i (by omega)) (fun i hi => wide i (by omega))
        (fun a => C (s a)) ⟨u,v,hu,hv,diff⟩
    refine ⟨_,_,extend (fun a => (hs a).1) hf,extend (fun a => (hs a).1) hg,?_,?_⟩
    · intro i hi
      by_cases e : i = n+1
      · simpa [e] using (show s (f n) ≠ s (g n) from fun h => last (congrArg C h))
      · simpa [e] using sep i (by omega)
    · simpa using last

private lemma chain (f : ℕ → V)
    (ad : ∀ i < n, G.Adj (f i) (f (i+1)))
    (inj : ∀ i ≤ n, ∀ j ≤ n, f i = f j → i = j) :
    ∃ p : G.Walk (f 0) (f n), p.IsPath ∧ p.length = n ∧
      ∀ z ∈ p.support, ∃ i ≤ n, f i = z := by
  induction n with
  | zero =>
    refine ⟨.nil, .nil, rfl, ?_⟩
    intro z hz
    exact ⟨0,le_rfl,(by simpa using hz : z = f 0).symm⟩
  | succ n ih =>
    obtain ⟨p,hp,plen,supp⟩ :=
      ih (fun i hi => ad i (by omega)) (fun i hi j hj => inj i (by omega) j (by omega))
    have fresh : f (n+1) ∉ p.support := by
      intro h
      obtain ⟨i,hi,e⟩ := supp _ h
      have := inj i (by omega) (n+1) le_rfl e
      omega
    have step := ad n (Nat.lt_succ_self n)
    refine ⟨p.concat step, hp.concat fresh step, by simp [plen], ?_⟩
    intro z hz
    simp only [Walk.support_concat,List.mem_append,List.mem_singleton] at hz
    rcases hz with h | h
    · obtain ⟨i,hi,eq⟩ := supp z h
      exact ⟨i,by omega,eq⟩
    · exact ⟨n+1,le_rfl,h.symm⟩

variable {x y : V}

def Aligned (R : (ℕ → V) → Prop) (n : ℕ) : Prop :=
  ∀ i ≤ n, ∀ j ≤ n, ∀ a, AtLayer R i a → AtLayer R j a → i = j

private lemma realize {f : ℕ → V} (hf : Track G R n f) (aligned : Aligned R n)
    (xy : x ≠ y) (interior : ∀ i ≤ n, ∀ z, AtLayer R i z → z ≠ x ∧ z ≠ y)
    (left : ∀ p, R p → G.Adj x (p 0)) (right : ∀ p, R p → G.Adj (p n) y) :
    ∃ p : G.Walk x y, p.IsPath ∧ p.length = n+2 ∧
      ∀ z ∈ p.support, z = x ∨ z = y ∨ ∃ i ≤ n, f i = z := by
  have inj : ∀ i ≤ n, ∀ j ≤ n, f i = f j → i = j := by
    intro i hi j hj e
    exact aligned i hi j hj (f j) (e ▸ hf.1 i hi) (hf.1 j hj)
  obtain ⟨p,hp,plen,supp⟩ := chain f hf.2 inj
  have avoid : ∀ z ∈ p.support, z ≠ x ∧ z ≠ y := by
    intro z hz
    obtain ⟨i,hi,rfl⟩ := supp z hz
    exact interior i hi _ (hf.1 i hi)
  have xa : G.Adj x (f 0) := by
    obtain ⟨u,hu,e⟩ := hf.1 0 (Nat.zero_le _)
    rw [← e]
    exact left u hu
  have by' : G.Adj (f n) y := by
    obtain ⟨v,hv,e⟩ := hf.1 n le_rfl
    rw [← e]
    exact right v hv
  refine ⟨.cons xa (p.concat by'),?_,by simp [plen],?_⟩
  · refine (hp.concat (fun h => (avoid y h).2 rfl) by').cons ?_
    simp [xy,show x ∉ p.support from fun h => (avoid x h).1 rfl]
  · intro z hz
    simp only [Walk.support_cons,Walk.support_concat,List.mem_append,List.mem_cons,
      List.not_mem_nil,or_false] at hz
    rcases hz with h | h | h
    · exact .inl h
    · exact .inr (.inr (supp z h))
    · exact .inr (.inl h)

/-- A simple cycle of exactly twice the common length, even if the
given paths themselves happen to pairwise intersect in their interiors. -/
theorem cycle_of_wide (xy : x ≠ y)
    (adj : ∀ p, R p → ∀ i < n, G.Adj (p i) (p (i+1)))
    (left : ∀ p, R p → G.Adj x (p 0)) (right : ∀ p, R p → G.Adj (p n) y)
    (interior : ∀ i ≤ n, ∀ z, AtLayer R i z → z ≠ x ∧ z ≠ y)
    (aligned : Aligned R n)
    (wide : ∀ i ≤ n, ∃ f g, R f ∧ R g ∧ f i ≠ g i) :
    ∃ c : G.Walk x x, c.IsCycle ∧ c.length = 2 * (n+2) := by
  obtain ⟨f,g,hf,hg,sep,_⟩ := tracks adj wide id (wide n le_rfl)
  obtain ⟨p,hp,lp,sp⟩ := realize hf aligned xy interior left right
  obtain ⟨q,hq,lq,sq⟩ := realize hg aligned xy interior left right
  have meet : ∀ z ∈ p.support, z ∈ q.support → z = x ∨ z = y := by
    intro z a b
    rcases sp z a with h | h | ⟨i,hi,ei⟩
    · exact .inl h
    · exact .inr h
    rcases sq z b with h | h | ⟨j,hj,ej⟩
    · exact .inl h
    · exact .inr h
    have same := aligned i hi j hj z (ei ▸ hf.1 i hi) (ej ▸ hg.1 j hj)
    subst j
    exact (sep i hi (ei.trans ej.symm)).elim
  refine ⟨p.append q.reverse, OrdinaryEG.isCycle_append_reverse hp hq meet (by omega), ?_⟩
  rw [Walk.length_append, Walk.length_reverse, lp, lq]
  omega

/-- Local degree at least four, without local finiteness assumptions. -/
def High (G : SimpleGraph V) (z : V) : Prop :=
  ∃ a b c d, G.Adj z a ∧ G.Adj z b ∧ G.Adj z c ∧ G.Adj z d ∧
    a ≠ b ∧ c ≠ d ∧ a ≠ c ∧ a ≠ d ∧ b ≠ c ∧ b ≠ d

/-- Edge variation plus alignment forces a dyadic cycle or a high
vertex common to all paths. Each edge position can vary separately. -/
theorem cycle_or_high {k : ℕ} (length : n+2 = 2^k) (xy : x ≠ y)
    (adj : ∀ p, R p → ∀ i < n, G.Adj (p i) (p (i+1)))
    (left : ∀ p, R p → G.Adj x (p 0)) (right : ∀ p, R p → G.Adj (p n) y)
    (interior : ∀ i ≤ n, ∀ z, AtLayer R i z → z ≠ x ∧ z ≠ y)
    (aligned : Aligned R n)
    (first : ∃ f g, R f ∧ R g ∧ f 0 ≠ g 0)
    (last : ∃ f g, R f ∧ R g ∧ f n ≠ g n)
    (varies : ∀ i < n, ∃ f g, R f ∧ R g ∧ (f i ≠ g i ∨ f (i+1) ≠ g (i+1))) :
    (∃ c : G.Walk x x, c.IsCycle ∧ c.length = 2^(k+1)) ∨
    (∃ i, 0 < i ∧ i < n ∧ ∃ z, High G z ∧ ∀ p, R p → p i = z) := by
  classical
  by_cases wide : ∀ i ≤ n, ∃ f g, R f ∧ R g ∧ f i ≠ g i
  · obtain ⟨c,hc,lc⟩ := cycle_of_wide xy adj left right interior aligned wide
    exact .inl ⟨c,hc,by rw [lc,length,pow_succ,Nat.mul_comm]⟩
  push Not at wide
  obtain ⟨i,hi,one⟩ := wide
  obtain ⟨u,v,hu,hv,d⟩ := first
  have pos : 0 < i := by
    by_contra! h
    have : i = 0 := by omega
    subst i
    exact d (one u v hu hv)
  have lt : i < n := by
    by_contra! h
    have : i = n := by omega
    subst i
    obtain ⟨f,g,hf,hg,ne⟩ := last
    exact ne (one f g hf hg)
  obtain ⟨j,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : i ≠ 0)
  obtain ⟨a,b,ha,hb,ab⟩ := varies j (by omega)
  obtain ⟨c,d,hc,hd,cd⟩ := varies (j+1) lt
  have before (p) (hp : R p) : G.Adj (u (j+1)) (p j) := by
    rw [one u p hu hp]
    exact (adj p hp j (by omega)).symm
  have after (p) (hp : R p) : G.Adj (u (j+1)) (p (j+2)) := by
    rw [one u p hu hp]
    exact adj p hp (j+1) lt
  have apart (p q) (hp : R p) (hq : R q) : p j ≠ q (j+2) := by
    intro e
    have := aligned j (by omega) (j+2) (by omega) (q (j+2)) ⟨p,hp,e⟩ ⟨q,hq,rfl⟩
    omega
  refine .inr ⟨j+1,pos,lt,u (j+1),?_,fun p hp => one p u hp hu⟩
  exact ⟨_,_,_,_,before a ha,before b hb,after c hc,after d hd,
    ab.resolve_right (not_not.mpr (one a b ha hb)),
    cd.resolve_left (not_not.mpr (one c d hc hd)),apart a c ha hc,
    apart a d ha hd,apart b c hb hc,apart b d hb hd⟩

private lemma square {a b z : V} (xz : x ≠ z) (ab : a ≠ b)
    (xa : G.Adj x a) (az : G.Adj a z) (xb : G.Adj x b) (bz : G.Adj b z) :
    ∃ c : G.Walk x x, c.IsCycle ∧ c.length = 4 := by
  have hp : (Walk.cons xa (.cons az .nil)).IsPath := by
    simp [Walk.cons_isPath_iff,xa.ne,az.ne,xz]
  have hq : (Walk.cons xb (.cons bz .nil)).IsPath := by
    simp [Walk.cons_isPath_iff,xb.ne,bz.ne,xz]
  have meet : ∀ u ∈ (Walk.cons xa (.cons az .nil)).support,
      u ∈ (Walk.cons xb (.cons bz .nil)).support → u = x ∨ u = z := by
    simp only [Walk.support_cons, Walk.support_nil, List.mem_cons, List.not_mem_nil]
    grind
  exact ⟨_,OrdinaryEG.isCycle_append_reverse hp hq meet (by simp),by simp⟩

/-- At the beginning of an oriented path, the first vertex has two
choices. If all paths agree in the third position, a first edge and an
edge entering that third vertex can be forbidden simultaneously. -/
def EndChoice (R : (ℕ → V) → Prop) (a b c : (ℕ → V) → V) : Prop :=
  (∃ u v, ∀ p, R p → a p = u ∨ a p = v) ∧
  (∃ p q, R p ∧ R q ∧ a p ≠ a q) ∧
  (∀ z, (∀ p, R p → c p = z) → ∀ u v, ∃ p, R p ∧ a p ≠ u ∧ b p ≠ v)

private lemma end_wide {a b c : (ℕ → V) → V}
    (choice : EndChoice R a b c)
    (xa : ∀ p, R p → G.Adj x (a p))
    (ab : ∀ p, R p → G.Adj (a p) (b p))
    (bc : ∀ p, R p → G.Adj (b p) (c p))
    (xb : ∀ p, R p → x ≠ b p)
    (ac : ∀ p, R p → a p ≠ c p)
    (free : ¬ ∃ v, ∃ w : G.Walk v v, w.IsCycle ∧ w.length = 4) :
    (∃ p q, R p ∧ R q ∧ b p ≠ b q) ∧ (∃ p q, R p ∧ R q ∧ c p ≠ c q) := by
  obtain ⟨⟨u,v,opts⟩,⟨p,q,hp,hq,d⟩,both⟩ := choice
  constructor
  · refine ⟨p,q,hp,hq,fun h => free ⟨x,?_⟩⟩
    exact square (xb p hp) d (xa p hp) (ab p hp) (xa q hq) (h.symm ▸ ab q hq)
  · by_contra! one
    have same : ∀ r, R r → c r = c p := fun r hr => one r p hr hp
    obtain ⟨r,hr,ru,_⟩ := both (c p) same u (b p)
    obtain ⟨s,hs,su,sr⟩ := both (c p) same u (b r)
    have rs := ((opts r hr).resolve_left ru).trans ((opts s hs).resolve_left su).symm
    have cs := one s r hs hr
    exact free ⟨a r,square (ac r hr) sr.symm (ab r hr) (bc r hr)
      (rs.symm ▸ ab s hs) (cs ▸ bc s hs)⟩

/-- The eight-edge case of the aligned return obstruction. The two end
choices are explicit local hypotheses, justified separately in the minimum. -/
theorem eight (xy : x ≠ y)
    (adj : ∀ p, R p → ∀ i < 6, G.Adj (p i) (p (i+1)))
    (left : ∀ p, R p → G.Adj x (p 0)) (right : ∀ p, R p → G.Adj (p 6) y)
    (interior : ∀ i ≤ 6, ∀ z, AtLayer R i z → z ≠ x ∧ z ≠ y)
    (aligned : Aligned R 6)
    (start : EndChoice R (· 0) (· 1) (· 2))
    (finish : EndChoice R (· 6) (· 5) (· 4)) :
    ∃ v, ∃ c : G.Walk v v, c.IsCycle ∧ (c.length = 4 ∨ c.length = 8 ∨ c.length = 16) := by
  by_cases sq : ∃ v, ∃ w : G.Walk v v, w.IsCycle ∧ w.length = 4
  · obtain ⟨v,w,hw,d⟩ := sq
    exact ⟨v,w,hw,.inl d⟩
  have diff (p q) (hp : R p) (hq : R q) (i j : ℕ) (hi : i ≤ 6) (hj : j ≤ 6)
      (d : i ≠ j) : p i ≠ q j :=
    fun e => d (aligned i hi j hj (q j) ⟨p,hp,e⟩ ⟨q,hq,rfl⟩)
  obtain ⟨w1,w2⟩ := end_wide start left (fun p h => adj p h 0 (by decide))
    (fun p h => adj p h 1 (by decide))
    (fun p h => (interior 1 (by decide) _ ⟨p,h,rfl⟩).1.symm)
    (fun p h => diff p p h h 0 2 (by decide) (by decide) (by decide)) sq
  obtain ⟨w5,w4⟩ := end_wide finish (fun p h => (right p h).symm)
    (fun p h => (adj p h 5 (by decide)).symm) (fun p h => (adj p h 4 (by decide)).symm)
    (fun p h => (interior 5 (by decide) _ ⟨p,h,rfl⟩).2.symm)
    (fun p h => diff p p h h 6 4 (by decide) (by decide) (by decide)) sq
  have front : ∀ i ≤ 2, ∃ p q, R p ∧ R q ∧ p i ≠ q i := by
    intro i hi
    rcases show i = 0 ∨ i = 1 ∨ i = 2 by omega with rfl | rfl | rfl
    · exact start.2.1
    · exact w1
    · exact w2
  by_cases middle : ∃ p q, R p ∧ R q ∧ p 3 ≠ q 3
  · have wide : ∀ i ≤ 6, ∃ p q, R p ∧ R q ∧ p i ≠ q i := by
      intro i hi
      rcases show i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 ∨ i = 4 ∨ i = 5 ∨ i = 6 by omega with rfl | rfl | rfl | rfl | rfl | rfl | rfl
      · exact start.2.1
      · exact w1
      · exact w2
      · exact middle
      · exact w4
      · exact w5
      · exact finish.2.1
    obtain ⟨c,hc,len⟩ := cycle_of_wide xy adj left right interior aligned wide
    exact ⟨x,c,hc,.inr (.inr len)⟩
  push Not at middle
  obtain ⟨p,_,hp,_,_⟩ := start.2.1
  have xne := (interior 3 (by decide) _ ⟨p,hp,rfl⟩).1.symm
  have last : ∀ q, R q → G.Adj (q 2) (p 3) := by
    intro q hq
    rw [middle p q hp hq]
    exact adj q hq 2 (by decide)
  have inside : ∀ i ≤ 2, ∀ z, AtLayer R i z → z ≠ x ∧ z ≠ p 3 := by
    rintro i hi z ⟨q,hq,rfl⟩
    exact ⟨(interior i (by omega) _ ⟨q,hq,rfl⟩).1,
      diff q p hq hp i 3 (by omega) (by decide) (by omega)⟩
  have al : Aligned R 2 := fun i hi j hj => aligned i (by omega) j (by omega)
  obtain ⟨c,hc,len⟩ := cycle_of_wide xne (fun q hq i hi => adj q hq i (by omega))
    left last inside al front
  exact ⟨x,c,hc,.inr (.inl len)⟩

end OzzyLayers
