import SpanningReturns

/-! The first long ear between two terminals with disjoint neighborhoods. -/
namespace OzzyReturn
open SimpleGraph OrdinaryEG Finset
variable {V : Type*} [DecidableEq V] {G : SimpleGraph V}
  {S U : Finset V} {x y a b c d m n : V}

private def Four (G : SimpleGraph V) (S : Finset V) (x y a b : V) : Prop :=
  ∃ m ∈ S, a ∈ S ∧ b ∈ S ∧ [x,a,m,b,y].Nodup ∧
    G.Adj x a ∧ G.Adj a m ∧ G.Adj m b ∧ G.Adj b y

private lemma two_pairs (R : V → V → Prop)
    (h : ∀ e f, ∃ a b, R a b ∧ (x ≠ e ∨ a ≠ f) ∧ (y ≠ e ∨ b ≠ f)) :
    ∃ a b c d, R a b ∧ R c d ∧ a ≠ c ∧ b ≠ d := by
  obtain ⟨a,b,ab,_⟩ := h x x
  obtain ⟨c,d,cd,hc,_⟩ := h x a
  obtain ⟨f,g,fg,_,hg⟩ := h y b
  have ac := (hc.resolve_left (not_not.mpr rfl)).symm
  have bg := (hg.resolve_left (not_not.mpr rfl)).symm
  by_cases bd : b = d
  · by_cases af : a = f
    · subst f d
      exact ⟨c,b,a,g,cd,fg,ac.symm,bg⟩
    exact ⟨a,b,f,g,ab,fg,af,bg⟩
  exact ⟨a,b,c,d,ab,cd,ac,bd⟩

private lemma split_degree [DecidableRel G.Adj] (sub : U ⊆ S) (v : V) :
    degOn G (S \ U) v + degOn G U v = degOn G S v := by
  unfold degOn
  have dis : Disjoint ((S \ U).filter (G.Adj v)) (U.filter (G.Adj v)) := by
    exact disjoint_left.mpr fun _ h k => (mem_sdiff.mp (mem_filter.mp h).1).2 (mem_filter.mp k).1
  rw [← card_union_of_disjoint dis, ← filter_union, sdiff_union_of_subset sub]

private lemma two_inside [DecidableRel G.Adj] {v p q : V}
    (hp : p ∈ U) (hq : q ∈ U) (ne : p ≠ q) (vp : G.Adj v p) (vq : G.Adj v q) :
    2 ≤ degOn G U v := by
  rw [← card_pair ne]
  apply card_le_card
  intro z hz
  simp only [mem_insert, mem_singleton] at hz
  rcases hz with rfl|rfl
  · exact mem_filter.mpr ⟨hp,vp⟩
  · exact mem_filter.mpr ⟨hq,vq⟩

private lemma three_inside [DecidableRel G.Adj] {v p q r : V}
    (hp : p ∈ U) (hq : q ∈ U) (hr : r ∈ U) (pq : p ≠ q) (pr : p ≠ r) (qr : q ≠ r)
    (vp : G.Adj v p) (vq : G.Adj v q) (vr : G.Adj v r) :
    3 ≤ degOn G U v := by
  have three : ({p,q,r} : Finset V).card = 3 := by
    rw [card_insert_of_notMem (by simp [pq,pr]), card_pair qr]
  rw [← three]
  apply card_le_card
  intro z hz
  simp only [mem_insert, mem_singleton] at hz
  rcases hz with rfl|rfl|rfl
  · exact mem_filter.mpr ⟨hp,vp⟩
  · exact mem_filter.mpr ⟨hq,vq⟩
  · exact mem_filter.mpr ⟨hr,vr⟩

private lemma incompatible [DecidableRel G.Adj] {N : ℕ}
    (small : DefectBound G N) (big : 6 < S.card) (bound : S.card ≤ N+1)
    (hx : x ∈ S) (hy : y ∈ S) (dx : degOn G S x = 2) (dy : degOn G S y = 2)
    (full : ∀ v ∈ S, v ≠ x → v ≠ y → 3 ≤ degOn G S v)
    (cubic : ∀ v ∈ S, G.Adj x v ∨ G.Adj y v → degOn G S v = 3)
    (sep : ∀ v ∈ S, G.Adj x v → ¬ G.Adj y v) (avoid : ¬ DyadicOn G S)
    (first : Four G S x y a b) (second : Four G S x y c d)
    (ac : a ≠ c) (bd : b ≠ d) : False := by
  obtain ⟨m,hm,ha,hb,p,xa,am,mb,by'⟩ := first
  obtain ⟨n,hn,hc,hd,q,xc,cn,nd,dy'⟩ := second
  simp only [List.nodup_cons,List.mem_cons,List.not_mem_nil,not_false_eq_true,
    or_false,not_or,List.nodup_nil,and_true] at p q
  have ad : a ≠ d := by rintro rfl; exact sep a ha xa dy'.symm
  have bc : b ≠ c := by rintro rfl; exact sep b hb xc by'.symm
  have mn : m ≠ n := by
    rintro rfl
    apply avoid
    have p1 : (Walk.cons xa (.cons am .nil)).IsPath := by
      simp [Walk.cons_isPath_iff]; grind
    have q1 : (Walk.cons xc (.cons cn .nil)).IsPath := by
      simp [Walk.cons_isPath_iff]; grind
    apply dyadicOn_of_ear p1 q1 _ _ _ (by decide : 2 ≤ 2) (by simp)
    all_goals simp only [Walk.support_cons, Walk.support_nil, List.mem_cons, List.not_mem_nil]; grind
  have cross : m = c ∨ m = d ∨ n = a ∨ n = b := by
    by_contra! miss
    apply avoid
    have p1 : (Walk.cons xa (.cons am (.cons mb (.cons by' .nil)))).IsPath := by
      simp [Walk.cons_isPath_iff]; grind
    have q1 : (Walk.cons xc (.cons cn (.cons nd (.cons dy' .nil)))).IsPath := by
      simp [Walk.cons_isPath_iff]; grind
    apply dyadicOn_of_ear p1 q1 _ _ _ (by decide : 2 ≤ 3) (by simp)
    all_goals simp only [Walk.support_cons, Walk.support_nil, List.mem_cons, List.not_mem_nil]; grind
  let U : Finset V := {x,y,a,b,c,d}
  have ux : x ∈ U := by simp [U]
  have uy : y ∈ U := by simp [U]
  have ua : a ∈ U := by simp [U]
  have ub : b ∈ U := by simp [U]
  have uc : c ∈ U := by simp [U]
  have ud : d ∈ U := by simp [U]
  have sub : U ⊆ S := by intro z hz; simp only [U,mem_insert,mem_singleton] at hz; grind
  have outside (v : V) (hv : v ∈ S) (t : G.Adj x v ∨ G.Adj y v)
      (l : 3 ≤ degOn G U v) : degOn G (S \ U) v = 0 := by
    have := split_degree (G := G) sub v
    have := cubic v hv t
    omega
  have mout (h : m = c ∨ m = d) : degOn G (S \ U) m = 0 := by
    rcases h with h|h
    · apply outside m hm (.inl (h.symm ▸ xc))
      exact three_inside ua ub ux (by grind) (by grind) (by grind) am.symm mb (h.symm ▸ xc.symm)
    · apply outside m hm (.inr (h.symm ▸ dy'.symm))
      exact three_inside ua ub uy (by grind) (by grind) (by grind) am.symm mb (h.symm ▸ dy')
  have nout (h : n = a ∨ n = b) : degOn G (S \ U) n = 0 := by
    rcases h with h|h
    · apply outside n hn (.inl (h.symm ▸ xa))
      exact three_inside uc ud ux (by grind) (by grind) (by grind) cn.symm nd (h.symm ▸ xa.symm)
    · apply outside n hn (.inr (h.symm ▸ by'.symm))
      exact three_inside uc ud uy (by grind) (by grind) (by grind) cn.symm nd (h.symm ▸ by')
  have closed {v w : V} (hz : degOn G (S \ U) v = 0) (hw : w ∈ S) (e : G.Adj v w) : w ∈ U := by
    by_contra h
    have : 0 < degOn G (S \ U) v := card_pos.mpr ⟨w,mem_filter.mpr ⟨mem_sdiff.mpr ⟨hw,h⟩,e⟩⟩
    omega
  have both : (m = c ∨ m = d) ∧ (n = a ∨ n = b) := by
    have f (h : m = c ∨ m = d) : n = a ∨ n = b := by
      have t := closed (mout h) hn (h.elim (fun e => e.symm ▸ cn) (fun e => e.symm ▸ nd.symm))
      simp only [U,mem_insert,mem_singleton] at t
      grind
    have g (h : n = a ∨ n = b) : m = c ∨ m = d := by
      have t := closed (nout h) hm (h.elim (fun e => e.symm ▸ am) (fun e => e.symm ▸ mb.symm))
      simp only [U,mem_insert,mem_singleton] at t
      grind
    grind
  have um : m ∈ U := by grind
  have un : n ∈ U := by grind
  have low (z : V) (h : z ∈ U) : degOn G (S \ U) z ≤ 1 := by
    have l : 2 ≤ degOn G U z := by
      simp only [U,mem_insert,mem_singleton] at h
      rcases h with rfl|rfl|rfl|rfl|rfl|rfl
      · exact two_inside ua uc ac xa xc
      · exact two_inside ub ud bd by'.symm dy'.symm
      · exact two_inside ux um (by grind) xa.symm am
      · exact two_inside uy um (by grind) by' mb.symm
      · exact two_inside ux un (by grind) xc.symm cn
      · exact two_inside uy un (by grind) dy' nd.symm
    have t : degOn G S z ≤ 3 := by
      simp only [U,mem_insert,mem_singleton] at h
      have := cubic a ha (.inl xa)
      have := cubic b hb (.inr by'.symm)
      have := cubic c hc (.inl xc)
      have := cubic d hd (.inr dy'.symm)
      grind
    have := split_degree (G := G) sub z
    omega
  have tight (z : V) (hz : z ∈ ({x,y,m,n} : Finset V)) : degOn G (S \ U) z = 0 := by
    have := split_degree (G := G) sub z
    simp only [mem_insert,mem_singleton] at hz
    have := two_inside ua uc ac xa xc
    have := two_inside ub ud bd by'.symm dy'.symm
    have := mout both.1
    have := nout both.2
    grind
  have card : U.card = 6 := by
    unfold U
    repeat rw [card_insert_of_notMem (by simp only [mem_insert,mem_singleton]; grind)]
    simp
  have zset : ({x,y,m,n} : Finset V) ⊆ U := by
    intro z hz; simp only [mem_insert,mem_singleton] at hz; grind
  have zcard : ({x,y,m,n} : Finset V).card = 4 := by
    repeat rw [card_insert_of_notMem (by simp only [mem_insert,mem_singleton]; grind)]
    simp
  have cut : (∑ v ∈ U, degOn G (S \ U) v) ≤ 2 := by
    rw [← sum_sdiff zset, sum_eq_zero tight, add_zero]
    refine (sum_le_sum fun i h => low i (mem_sdiff.mp h).1).trans ?_
    simp [card_sdiff_of_subset zset,card,zcard]
  have sz := card_sdiff_add_card_eq_card sub
  apply avoid
  refine DyadicOn.mono (S := S \ U) ?_ sdiff_subset
  apply small (S \ U) (card_pos.mp (by omega)) (by omega)
  rw [deg_sum] at cut
  refine le_trans (sum_le_sum ?_) cut
  intro z hz
  obtain ⟨hs,hz⟩ := mem_sdiff.mp hz
  have := full z hs (by grind) (by grind)
  have := split_degree (G := G) sub z
  omega

private lemma short_four {F : SimpleGraph V} (u v : V)
    (sub : F = G.deleteEdges {s(u,v)}) (sep : ∀ z ∈ S, G.Adj x z → ¬ G.Adj y z)
    (p : F.Walk x y) (hp : p.IsPath) (pin : ∀ z ∈ p.support, z ∈ S)
    (hl : p.length = 2 ∨ p.length = 4) :
    ∃ a b, Four G S x y a b ∧ (x ≠ u ∨ a ≠ v) ∧ (y ≠ u ∨ b ≠ v) := by
  subst F
  cases p with
  | nil => simp at hl
  | @cons _ a _ xa p =>
    cases p with
    | nil => simp at hl
    | @cons _ m _ am p =>
      cases p with
      | nil =>
        exact (sep a (pin a (by simp)) (deleteEdges_adj.mp xa).1 (deleteEdges_adj.mp am).1.symm).elim
      | @cons _ b _ mb p =>
        cases p with
        | nil => simp at hl
        | @cons _ w _ by' p =>
          cases p with
          | cons => simp at hl
          | nil =>
            have nd := hp.support_nodup
            simp only [Walk.support_cons, Walk.support_nil] at nd
            obtain ⟨xa,na⟩ := deleteEdges_adj.mp xa
            obtain ⟨yb,nb⟩ := deleteEdges_adj.mp by'.symm
            refine ⟨a,b,⟨m,pin m (by simp),pin a (by simp),pin b (by simp),nd,xa,
              (deleteEdges_adj.mp am).1,(deleteEdges_adj.mp mb).1,yb.symm⟩,?_,?_⟩
            · by_cases h : x = u
              · exact Or.inr fun e => na (by simp [h,e])
              exact Or.inl h
            · by_cases h : y = u
              · exact Or.inr fun e => nb (by simp [h,e])
              exact Or.inl h

/-- In the two-terminal minimum, disjoint neighborhoods force a
simple path between the terminals of power-of-two length at least eight. -/
theorem long_terminal [DecidableRel G.Adj] {N : ℕ}
    (small : ∀ (F : SimpleGraph V) [DecidableRel F.Adj], DefectBound F N)
    (big : 6 < S.card) (bound : S.card ≤ N + 1)
    (hx : x ∈ S) (hy : y ∈ S) (ne : x ≠ y)
    (dx : degOn G S x = 2) (dy : degOn G S y = 2)
    (full : ∀ v ∈ S, v ≠ x → v ≠ y → 3 ≤ degOn G S v)
    (cubic : ∀ v ∈ S, G.Adj x v ∨ G.Adj y v → degOn G S v = 3)
    (sep : ∀ v ∈ S, G.Adj x v → ¬ G.Adj y v) (avoid : ¬ DyadicOn G S) :
    ∃ (p : G.Walk x y) (k : ℕ), p.IsPath ∧ 3 ≤ k ∧ p.length = 2^k ∧
       ∀ z ∈ p.support, z ∈ S := by
  classical
  let A : Finset V := {x,y}
  have sub : A ⊆ S := by
    intro z hz
    simp only [A,mem_insert,mem_singleton] at hz
    exact hz.elim (fun e => e.symm ▸ hx) (fun e => e.symm ▸ hy)
  have card : A.card = 2 := card_pair ne
  have sz := card_sdiff_add_card_eq_card sub
  have dis : Disjoint (S \ A) A := disjoint_left.mpr fun _ h => (mem_sdiff.mp h).2
  have good : ∀ z ∈ S \ A, 3 ≤ degOn G (S \ A ∪ A) z := by
    rw [sdiff_union_of_subset sub]
    intro z hz
    obtain ⟨h,hz⟩ := mem_sdiff.mp hz
    simp only [A, mem_insert, mem_singleton,not_or] at hz
    exact full z h hz.1 hz.2
  by_contra bad
  have short (u v : V) : ∃ a b, Four G S x y a b ∧ (x ≠ u ∨ a ≠ v) ∧ (y ≠ u ∨ b ≠ v) := by
    let F := G.deleteEdges {s(u,v)}
    obtain ⟨a,b,p,k,ha,hb,ab,hp,hk,hl,hi⟩ :=
      avoid_one (G := G) small (by omega) dis (card_pos.mp (by omega))
        (card_pos.mp (by omega)) (by rwa [sdiff_union_of_subset sub]) good u v
    have pin : ∀ z ∈ p.support, z ∈ S := by
      intro z hz
      by_cases t : z = a
      · exact t.symm ▸ sub ha
      by_cases e : z = b
      · exact e.symm ▸ sub hb
      exact (mem_sdiff.mp (hi z hz t e)).1
    have oriented : ∃ q : F.Walk x y, q.IsPath ∧ q.length = 2^k ∧ ∀ z ∈ q.support, z ∈ S := by
      simp only [A,mem_insert,mem_singleton] at ha hb
      rcases ha with rfl|rfl <;> rcases hb with rfl|rfl
      · exact (ab rfl).elim
      · exact ⟨p,hp,hl,pin⟩
      · exact ⟨p.reverse,hp.reverse,by rwa [Walk.length_reverse],
          by simpa only [Walk.support_reverse,List.mem_reverse] using pin⟩
      · exact (ab rfl).elim
    obtain ⟨q,hq,lq,inS⟩ := oriented
    by_cases high : 3 ≤ k
    · have le : F ≤ G := deleteEdges_le _
      exact (bad ⟨q.mapLe le,k,hq.mapLe le,high,by rwa [Walk.length_mapLe],
        by rwa [Walk.support_mapLe_eq_support]⟩).elim
    apply short_four u v rfl sep q hq inS
    have : k = 1 ∨ k = 2 := by omega
    rcases this with rfl|rfl <;> simp [lq]
  obtain ⟨a,b,c,d,f,g,ac,bd⟩ := two_pairs (Four G S x y) short
  exact incompatible (small G) big bound hx hy dx dy full cubic sep avoid f g ac bd

end OzzyReturn
