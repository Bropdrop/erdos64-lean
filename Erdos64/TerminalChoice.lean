module

public import Erdos64.TerminalDeficit

/-!
# Choosing edges incident to terminals

A degree-two vertex can be matched outside triangles exactly when its
neighbors are nonadjacent. Two such vertices with no common neighbor
can be matched on distinct edges. In a cubic dyadic-free graph, deleting
a vertex on a triangle produces such a pair at the two surviving corners.
If the graph has no triangle, any deleted vertex works.
-/

@[expose] public section

namespace Erdos64.TerminalChoice

variable {V : Type} {G : SimpleGraph V} {a b : V}

/-- No triangle of the graph passes through this vertex. -/
def clearAt (G : SimpleGraph V) (a : V) : Prop :=
  ∀ x y, G.Adj a x → G.Adj a y → ¬ G.Adj x y

/-- An edge at a vertex without triangles gives a one-edge matching. -/
private theorem swap [DecidableEq V] {u : V} (hau : G.Adj a u) (ha : clearAt G a) :
    AdmissibleMatching G (Equiv.swap a u) := by
  refine ⟨Equiv.swap_apply_self _ _,?_,?_,⟨a, by rw [Equiv.swap_apply_left]; exact hau.ne.symm⟩⟩
  · intro z hz
    by_cases e : z = a
    · rw [e, Equiv.swap_apply_left]
      exact hau
    by_cases e' : z = u
    · rw [e', Equiv.swap_apply_right]
      exact hau.symm
    exact (hz (Equiv.swap_apply_of_ne_of_ne e e')).elim
  · intro z hz t h1 h2
    by_cases e : z = a
    · rw [e, Equiv.swap_apply_left] at h2
      exact ha u t hau (e ▸ h1) h2
    by_cases e' : z = u
    · rw [e', Equiv.swap_apply_right] at h2
      exact ha u t hau h2 (e' ▸ h1)
    exact hz (Equiv.swap_apply_of_ne_of_ne e e')

/-- The two indicated edges, with all other vertices fixed. -/
private theorem two_edges {u v : V} (ha : clearAt G a) (hb : clearAt G b)
    (hau : G.Adj a u) (hbv : G.Adj b v)
    (hab : a ≠ b) (hub : u ≠ b) (hva : v ≠ a) (huv : u ≠ v) :
    ∃ f, AdmissibleMatching G f ∧ f a = u ∧ f b = v ∧
      ∀ z, f z ≠ z → z = a ∨ z = u ∨ z = b ∨ z = v := by
  classical
  let f (z : V) := if z = a then u else if z = u then a else
    if z = b then v else if z = v then b else z
  have fa : f a = u := by simp [f]
  have fu : f u = a := by simp [f, hau.ne.symm]
  have fb : f b = v := by simp [f, hab.symm, hub.symm]
  have fv : f v = b := by simp [f, hva, huv.symm, hbv.ne.symm]
  have supp (z : V) (hz : f z ≠ z) : z = a ∨ z = u ∨ z = b ∨ z = v := by
    by_contra! h
    exact hz (by simp [f, h])
  refine ⟨f,⟨?_,?_,?_,⟨a, by rw [fa]; exact hau.ne.symm⟩⟩,fa,fb,supp⟩
  · intro z
    by_cases hz : f z = z
    · rw [hz, hz]
    rcases supp z hz with rfl|rfl|rfl|rfl
    · rw [fa, fu]
    · rw [fu, fa]
    · rw [fb, fv]
    · rw [fv, fb]
  · intro z hz
    rcases supp z hz with rfl|rfl|rfl|rfl
    · rw [fa]; exact hau
    · rw [fu]; exact hau.symm
    · rw [fb]; exact hbv
    · rw [fv]; exact hbv.symm
  · intro z hz t h1 h2
    rcases supp z hz with rfl|rfl|rfl|rfl
    · rw [fa] at h2
      exact ha _ _ hau h1 h2
    · rw [fu] at h2
      exact ha _ _ hau h2 h1
    · rw [fb] at h2
      exact hb _ _ hbv h1 h2
    · rw [fv] at h2
      exact hb _ _ hbv h2 h1

section Terminal

variable [Fintype V] [DecidableRel G.Adj]

/-- In the two-terminal case this already saves the required one unit
of deficit. All vertices away from the selected pair are fixed. -/
theorem select_one (hd : G.degree a = 2) (ha : clearAt G a) :
    ∃ f, AdmissibleMatching G f ∧ f a ≠ a ∧ 1 ≤ (terminalEdges G f).card ∧
      ∀ z, f z ≠ z → z = a ∨ z = f a := by
  classical
  obtain ⟨u,hau⟩ := (G.degree_pos_iff_exists_adj a).mp (by omega)
  have hm : Equiv.swap a u a ≠ a := by rw [Equiv.swap_apply_left]; exact hau.ne.symm
  refine ⟨_,swap hau ha,hm,Finset.card_pos.mpr ⟨_,terminalEdges_mem hd hm⟩,?_⟩
  intro z hz
  rw [Equiv.swap_apply_left]
  by_contra! h
  exact hz (Equiv.swap_apply_of_ne_of_ne h.1 h.2)

/-- The exact obstruction at a single terminal. -/
theorem movable_iff (hd : G.degree a = 2) :
    (∃ f, AdmissibleMatching G f ∧ f a ≠ a) ↔ clearAt G a := by
  classical
  constructor
  · rintro ⟨f,M,hm⟩ x y hax hay hxy
    obtain ⟨u,v,-,he⟩ := Finset.card_eq_two.mp ((G.card_neighborFinset_eq_degree a).trans hd)
    have hmem (z : V) (hz : G.Adj a z) : z = u ∨ z = v := by
      simpa [he] using (G.mem_neighborFinset a z).mpr hz
    have hfx : f a ≠ x := fun h => M.triangle _ hm _ hay (h.symm ▸ hxy)
    have hfy : f a ≠ y := fun h => M.triangle _ hm _ hax (h.symm ▸ hxy.symm)
    have h₁ := hmem _ hax
    have h₂ := hmem _ hay
    have h₃ := hmem _ (M.edge _ hm)
    have := hxy.ne
    grind
  · intro ha
    obtain ⟨f,M,hm,-⟩ := select_one hd ha
    exact ⟨f,M,hm⟩

/-- If the two terminals have no common neighbor, choose a separate
edge at each. This works even when they are adjacent. -/
theorem select_two (hab : a ≠ b) (ha : clearAt G a) (hb : clearAt G b)
    (hda : G.degree a = 2) (hdb : G.degree b = 2)
    (hn : ∀ z, G.Adj a z → ¬ G.Adj b z) :
    ∃ f, AdmissibleMatching G f ∧ f a ≠ a ∧ f b ≠ b ∧ f a ≠ b ∧
      2 ≤ (terminalEdges G f).card ∧
      ∀ z, f z ≠ z → z = a ∨ z = f a ∨ z = b ∨ z = f b := by
  classical
  obtain ⟨u,hu,hub⟩ := Finset.exists_mem_ne (s := G.neighborFinset a)
    (by rw [G.card_neighborFinset_eq_degree, hda]; decide) b
  obtain ⟨v,hv,hva⟩ := Finset.exists_mem_ne (s := G.neighborFinset b)
    (by rw [G.card_neighborFinset_eq_degree, hdb]; decide) a
  have hau := (G.mem_neighborFinset _ _).mp hu
  have hbv := (G.mem_neighborFinset _ _).mp hv
  have huv : u ≠ v := fun h => hn v (h ▸ hau) hbv
  obtain ⟨f,M,fa,fb,hf⟩ := two_edges ha hb hau hbv hab hub hva huv
  have hma : f a ≠ a := by rw [fa]; exact hau.ne.symm
  have hmb : f b ≠ b := by rw [fb]; exact hbv.ne.symm
  have he : f a ≠ b := by rw [fa]; exact hub
  exact ⟨f,M,hma,hmb,he,two_le_terminalEdges hab hda hdb hma hmb he,by rwa [fa,fb]⟩

end Terminal

section Cubic

variable [Fintype V] [DecidableEq V] {B : SimpleGraph V} [DecidableRel B.Adj]
  {r : V}

private theorem degree_delete (a : {v : V // v ≠ r}) :
    (B.induce {v | v ≠ r}).degree a =
      B.degree a - if B.Adj r a.val then 1 else 0 := by
  let K := B.induce {v | v ≠ r}
  have he : (K.neighborFinset a).image Subtype.val = (B.neighborFinset a.val).erase r := by
    ext z
    rw [Finset.mem_image, Finset.mem_erase, B.mem_neighborFinset]
    constructor
    · rintro ⟨w,hw,rfl⟩
      exact ⟨w.property,(K.mem_neighborFinset _ _).mp hw⟩
    · rintro ⟨hneq,hz⟩
      exact ⟨⟨z,hneq⟩,(K.mem_neighborFinset _ _).mpr hz,rfl⟩
  have hk := congrArg Finset.card he
  rw [Finset.card_image_of_injective _ Subtype.val_injective, K.card_neighborFinset_eq_degree,
    Finset.card_erase_eq_ite, B.card_neighborFinset_eq_degree] at hk
  by_cases ha : B.Adj r a.val <;> simpa [B.mem_neighborFinset, B.adj_comm a.val r, ha] using hk

/-- Deleting the root makes its cubic neighbors into degree-two vertices. -/
theorem terminal_degree (hcubic : ∀ v, B.degree v = 3)
    (a : {v : V // v ≠ r}) (ha : B.Adj r a.val) :
    (B.induce {v | v ≠ r}).degree a = 2 := by
  rw [degree_delete, ite_eq_left ha, hcubic]

omit [Fintype V] [DecidableEq V] [DecidableRel B.Adj] in
/-- Two surviving neighbors of the root have no common neighbor in the
deleted graph. -/
theorem no_common (hf : ¬ HasDyadicCycle B) {a b : {v : V // v ≠ r}}
    (hab : a ≠ b) (ha : B.Adj r a.val) (hb : B.Adj r b.val)
    (z : {v : V // v ≠ r}) (haz : (B.induce {v | v ≠ r}).Adj a z) :
    ¬ (B.induce {v | v ≠ r}).Adj b z := by
  intro hbz
  exact z.property (commonNeighbor_unique_of_no_dyadic hf
    (fun e => hab (Subtype.ext e)) haz hbz ha.symm hb.symm)

private theorem clear_of_adj {K : SimpleGraph V} [DecidableRel K.Adj]
    (hda : K.degree a = 2) (hab : K.Adj a b) (hn : ∀ z, K.Adj a z → ¬ K.Adj b z) :
    clearAt K a := by
  obtain ⟨u,v,-,he⟩ := Finset.card_eq_two.mp ((K.card_neighborFinset_eq_degree a).trans hda)
  have hmem (z : V) (hz : K.Adj a z) : z = u ∨ z = v := by
    simpa [he] using (K.mem_neighborFinset a z).mpr hz
  intro x y hx hy hxy
  have hbx : b ≠ x := fun h => hn y hy (h.symm ▸ hxy)
  have hby : b ≠ y := fun h => hn x hx (h.symm ▸ hxy.symm)
  have h₁ := hmem _ hab
  have h₂ := hmem _ hx
  have h₃ := hmem _ hy
  have := hxy.ne
  grind

/-- Choose a root on a triangle if possible. If no such root exists, any
root is allowed. The two surviving corners of a root triangle have no
triangle after deletion, since any third vertex would be a second
common neighbor. -/
theorem clear_neighbors (hcubic : ∀ v, B.degree v = 3) (hf : ¬ HasDyadicCycle B)
    (r : V) (hr : clearAt B r → ∀ x, clearAt B x) :
    ∃ a b : {v : V // v ≠ r}, a ≠ b ∧ B.Adj r a.val ∧ B.Adj r b.val ∧
      clearAt (B.induce {v | v ≠ r}) a ∧ clearAt (B.induce {v | v ≠ r}) b := by
  by_cases h : clearAt B r
  · obtain ⟨a,ha,b,hb,hab⟩ := Finset.one_lt_card.mp
      (show 1 < (B.neighborFinset r).card by rw [B.card_neighborFinset_eq_degree,hcubic]; decide)
    have ha' := (B.mem_neighborFinset _ _).mp ha
    have hb' := (B.mem_neighborFinset _ _).mp hb
    exact ⟨⟨a,ha'.ne.symm⟩,⟨b,hb'.ne.symm⟩,fun e => hab (congrArg Subtype.val e),ha',hb',
      fun x y => hr h a x.val y.val,fun x y => hr h b x.val y.val⟩
  unfold clearAt at h
  push Not at h
  obtain ⟨x,y,hx,hy,hxy⟩ := h
  let a : {v : V // v ≠ r} := ⟨x,hx.ne.symm⟩
  let b : {v : V // v ≠ r} := ⟨y,hy.ne.symm⟩
  have hab : a ≠ b := fun e => hxy.ne (congrArg Subtype.val e)
  have e : (B.induce {v | v ≠ r}).Adj a b := hxy
  exact ⟨a,b,hab,hx,hy,
    clear_of_adj (terminal_degree hcubic a hx) e (no_common hf hab hx hy),
    clear_of_adj (terminal_degree hcubic b hy) e.symm (no_common hf hab.symm hy hx)⟩

/-- Every such choice of root admits two disjoint, triangle-free edges
at distinct terminals in the deleted graph. -/
theorem cubic_preselection (hcubic : ∀ v, B.degree v = 3) (hf : ¬ HasDyadicCycle B)
    (r : V) (hr : clearAt B r → ∀ x, clearAt B x) :
    ∃ f, AdmissibleMatching (B.induce {v | v ≠ r}) f ∧
      2 ≤ (terminalEdges (B.induce {v | v ≠ r}) f).card := by
  obtain ⟨a,b,hab,ha,hb,hca,hcb⟩ := clear_neighbors hcubic hf r hr
  obtain ⟨f,M,-,-,-,hcard,-⟩ := select_two hab hca hcb
    (terminal_degree hcubic a ha) (terminal_degree hcubic b hb) (no_common hf hab ha hb)
  exact ⟨f,M,hcard⟩

/-- In particular the requisite preselection exists for some deletion
in every nonempty cubic graph avoiding dyadic cycles. -/
theorem exists_cubic_preselection [Nonempty V] (hcubic : ∀ v, B.degree v = 3)
    (hf : ¬ HasDyadicCycle B) :
    ∃ r : V, ∃ f, AdmissibleMatching (B.induce {v | v ≠ r}) f ∧
      2 ≤ (terminalEdges (B.induce {v | v ≠ r}) f).card := by
  by_cases h : ∀ x, clearAt B x
  · obtain ⟨r⟩ := ‹Nonempty V›
    exact ⟨r,cubic_preselection hcubic hf r (fun _ => h)⟩
  obtain ⟨r,hr⟩ := not_forall.mp h
  exact ⟨r,cubic_preselection hcubic hf r (fun he => (hr he).elim)⟩

end Cubic

/-- An injective choice of partners outside the selected vertex set
specifies an admissible matching as soon as the chosen edges avoid
triangles. Its support contains no additional edges. -/
private theorem from_partners (T : Finset V) (ht : T.Nonempty) (u : T → V)
    (hi : Function.Injective u) (ho : ∀ t, u t ∉ T)
    (he : ∀ t : T, G.Adj t.val (u t))
    (hc : ∀ (t : T) z, G.Adj t.val z → ¬ G.Adj (u t) z) :
    ∃ f, AdmissibleMatching G f ∧ (∀ t : T, f t.val = u t) ∧
      ∀ z, f z ≠ z → ∃ t : T, z = t.val ∨ z = u t := by
  classical
  let f (z : V) := if h : z ∈ T then u ⟨z,h⟩ else
    if e : ∃ t, u t = z then (Classical.choose e).val else z
  have fl (t : T) : f t.val = u t := by simp [f,t.property]
  have fr (t : T) : f (u t) = t.val := by
    have h : ∃ s, u s = u t := ⟨t,rfl⟩
    simp only [f,ho t,h,↓reduceDIte]
    exact congrArg Subtype.val (hi (Classical.choose_spec h))
  have hs (z : V) (hz : f z ≠ z) : ∃ t : T, z = t.val ∨ z = u t := by
    by_cases h : z ∈ T
    · exact ⟨⟨z,h⟩,.inl rfl⟩
    by_cases h' : ∃ t, u t = z
    · obtain ⟨t,rfl⟩ := h'
      exact ⟨t,.inr rfl⟩
    exact (hz (by simp only [f,h,h',↓reduceDIte])).elim
  obtain ⟨x,hx⟩ := ht
  let t : T := ⟨x,hx⟩
  refine ⟨f,⟨?_,?_,?_,⟨t.val,by rw [fl]; exact (he t).ne.symm⟩⟩,fl,hs⟩
  · intro z
    by_cases hz : f z = z
    · rw [hz,hz]
    obtain ⟨i,rfl|rfl⟩ := hs z hz
    · rw [fl,fr]
    · rw [fr,fl]
  · intro z hz
    obtain ⟨i,rfl|rfl⟩ := hs z hz
    · rw [fl]; exact he i
    · rw [fr]; exact (he i).symm
  · intro z hz w h1 h2
    obtain ⟨i,rfl|rfl⟩ := hs z hz
    · rw [fl] at h2
      exact hc i w h1 h2
    · rw [fr] at h2
      exact hc i w h2 h1

section Maximum

variable [Fintype V] [DecidableRel G.Adj]

/-- Degree-two vertices that are on no triangle. -/
noncomputable def available (G : SimpleGraph V) [DecidableRel G.Adj] : Finset V := by
  classical
  exact Finset.univ.filter fun x => G.degree x = 2 ∧ clearAt G x

theorem mem_available {x : V} : x ∈ available G ↔ G.degree x = 2 ∧ clearAt G x := by
  classical
  simp [available]

/-- Every selected terminal edge must have an available endpoint. This
upper bound does not require the no-common-neighbor hypothesis. -/
theorem terminal_upper {f : V → V} (M : AdmissibleMatching G f) :
    (terminalEdges G f).card ≤ (available G).card := by
  classical
  refine le_trans (Finset.card_le_card
    (show terminalEdges G f ⊆ (available G).image (fun z => s(z,f z)) from ?_))
    Finset.card_image_le
  intro e he
  obtain ⟨x,⟨hx,hm⟩,rfl⟩ := mem_terminalEdges_iff.mp he
  exact Finset.mem_image.mpr ⟨x,mem_available.mpr ⟨hx,(movable_iff hx).mp ⟨f,M,hm⟩⟩,rfl⟩

/-- Every terminal has a nonterminal neighbor when distinct terminals
have no common neighbor. -/
private theorem outside_terminals
    (hn : ∀ x y, x ≠ y → G.degree x = 2 → G.degree y = 2 →
      ∀ z, G.Adj x z → ¬ G.Adj y z)
    (a : V) (hda : G.degree a = 2) : ∃ u, G.Adj a u ∧ G.degree u ≠ 2 := by
  obtain ⟨x,hx,y,hy,hxy⟩ := Finset.one_lt_card.mp
    (show 1 < (G.neighborFinset a).card by rw [G.card_neighborFinset_eq_degree,hda]; decide)
  have hax := (G.mem_neighborFinset _ _).mp hx
  have hay := (G.mem_neighborFinset _ _).mp hy
  by_cases h : G.degree x = 2
  · exact ⟨y,hay,fun e => hn _ _ hxy h e a hax.symm hay.symm⟩
  · exact ⟨x,hax,h⟩

/-- Match all available terminals at once, each with a nonterminal.
The upper bound on the number of terminal edges is attained exactly. -/
theorem match_all
    (hn : ∀ x y, x ≠ y → G.degree x = 2 → G.degree y = 2 →
      ∀ z, G.Adj x z → ¬ G.Adj y z)
    (ha : (available G).Nonempty) :
    ∃ f, AdmissibleMatching G f ∧ (terminalEdges G f).card = (available G).card ∧
      (∀ x ∈ available G, f x ≠ x ∧ G.degree (f x) ≠ 2) ∧
      ∀ z, f z ≠ z → z ∈ available G ∨ f z ∈ available G := by
  classical
  let T := available G
  have ha' (t : T) : G.degree t.val = 2 ∧ clearAt G t.val := mem_available.mp t.property
  choose u he hd using fun t : T => outside_terminals hn t.val (ha' t).1
  have hi : Function.Injective u := by
    intro x y e
    apply Subtype.ext
    by_contra h
    exact hn x.val y.val h (ha' x).1 (ha' y).1 (u y) (e ▸ he x) (he y)
  have ho (t : T) : u t ∉ T := fun h => hd t (mem_available.mp h).1
  have hc (t : T) (z : V) := (ha' t).2 (u t) z (he t)
  obtain ⟨f,M,hf,hs⟩ := from_partners T ha u hi ho he hc
  have moved (x : V) (hx : x ∈ T) : f x ≠ x ∧ G.degree (f x) ≠ 2 := by
    let t : T := ⟨x,hx⟩
    rw [show f x = u t from hf t]
    exact ⟨(he t).ne.symm,hd t⟩
  refine ⟨f,M,le_antisymm (terminal_upper M) ?_,moved,?_⟩
  · apply Finset.card_le_card_of_injOn (fun z => s(z,f z))
    · intro x hx
      exact terminalEdges_mem (mem_available.mp hx).1 (moved x hx).1
    · intro x hx y hy e
      rcases Sym2.eq_iff.mp e with h | h
      · exact h.1
      · exact ((moved x hx).2 (h.2.symm ▸ (mem_available.mp hy).1)).elim
  · intro z hz
    obtain ⟨t,rfl|rfl⟩ := hs z hz
    · exact .inl t.property
    · exact .inr (by rw [← hf t, M.inv t.val]; exact t.property)

/-- For every positive target this is a necessary and sufficient test
for a preselection. It includes the case of zero available terminals. -/
theorem preselection_iff
    (hn : ∀ x y, x ≠ y → G.degree x = 2 → G.degree y = 2 →
      ∀ z, G.Adj x z → ¬ G.Adj y z)
    {m : ℕ} (hm : 0 < m) :
    (∃ f, AdmissibleMatching G f ∧ m ≤ (terminalEdges G f).card) ↔
      m ≤ (available G).card := by
  constructor
  · rintro ⟨f,M,hf⟩
    exact hf.trans (terminal_upper M)
  · intro ha
    obtain ⟨f,M,e,-⟩ := match_all hn (Finset.card_pos.mp (hm.trans_le ha))
    exact ⟨f,M,ha.trans e.ge⟩

end Maximum

section Triangle

variable [Fintype V] [DecidableEq V] [DecidableRel G.Adj]

private theorem choose_exit {u v : V} (huv : G.Adj u v) (hdu : G.degree u = 2)
    (hn : ∀ z, G.Adj u z → ¬ G.Adj v z) :
    ∃ f, AdmissibleMatching G f ∧ 1 ≤ (terminalEdges G f).card ∧ f u ≠ v := by
  obtain ⟨w,hw,hne⟩ := Finset.exists_mem_ne (s := G.neighborFinset u)
    (by rw [G.card_neighborFinset_eq_degree, hdu]; decide) v
  have huw := (G.mem_neighborFinset _ _).mp hw
  have hm : Equiv.swap u w u ≠ u := by rw [Equiv.swap_apply_left]; exact huw.ne.symm
  exact ⟨_,swap huw (clear_of_adj hdu huv hn),
    Finset.card_pos.mpr ⟨_,terminalEdges_mem hdu hm⟩,by rwa [Equiv.swap_apply_left]⟩

/-- The only possible terminals are the old terminal b and the ends u,v
of one edge outside triangles. Each new terminal can be matched along
an edge other than uv. -/
private theorem select_exits (b : V) {u v : V} (huv : G.Adj u v)
    (hn : ∀ z, G.Adj u z → ¬ G.Adj v z)
    (hd : 2 ≤ G.minDegree) (ht : ∀ z, G.degree z = 2 → z = b ∨ z = u ∨ z = v) :
    degreeDeficit G ≤ 1 ∨ ∃ f, AdmissibleMatching G f ∧
      degreeDeficit G ≤ (terminalEdges G f).card + 1 ∧ f u ≠ v := by
  have cap (S : Finset V) (hs : ∀ z, G.degree z = 2 → z = b ∨ z ∈ S) :
      degreeDeficit G ≤ S.card + 1 := by
    rw [degreeDeficit_eq_card hd]
    refine (Finset.card_le_card (show _ ⊆ insert b S from ?_)).trans (Finset.card_insert_le ..)
    intro z hz
    exact Finset.mem_insert.mpr (hs _ (Finset.mem_filter.mp hz).2)
  have hn' (z : V) (hz : G.Adj v z) (hz' : G.Adj u z) := hn z hz' hz
  by_cases hu : G.degree u = 2
  · by_cases hv : G.degree v = 2
    · obtain ⟨f,M,-,-,he,hf,-⟩ :=
        select_two huv.ne (clear_of_adj hu huv hn) (clear_of_adj hv huv.symm hn') hu hv hn
      have h := cap {u,v} (by simpa using ht)
      rw [Finset.card_pair huv.ne] at h
      exact .inr ⟨f,M,by omega,he⟩
    · obtain ⟨f,M,hf,he⟩ := choose_exit huv hu hn
      have h := cap {u} (by
        intro z hz
        rcases ht z hz with h|h|h
        · exact .inl h
        · exact .inr (Finset.mem_singleton.mpr h)
        · exact (hv (h ▸ hz)).elim)
      rw [Finset.card_singleton] at h
      exact .inr ⟨f,M,by omega,he⟩
  by_cases hv : G.degree v = 2
  · obtain ⟨f,M,hf,he⟩ := choose_exit huv.symm hv hn'
    have h := cap {v} (by
      intro z hz
      rcases ht z hz with h|h|h
      · exact .inl h
      · exact (hu (h ▸ hz)).elim
      · exact .inr (Finset.mem_singleton.mpr h))
    rw [Finset.card_singleton] at h
    exact .inr ⟨f,M,by omega,fun e => he (e ▸ M.inv u)⟩
  left
  have h := cap ∅ (by
    intro z hz
    rcases ht z hz with h|h|h
    · exact .inl h
    · exact (hu (h ▸ hz)).elim
    · exact (hv (h ▸ hz)).elim)
  simpa using h

/-- In case R let a be a terminal on a triangle. Delete a. At most two
new degree-two vertices appear, each at an old triangle neighbor. Either
the remaining graph already has deficit at most one, or a matching
suffices to reach this threshold after contraction. The matching does
not use the edge between the two neighbors, so all its selected edges
avoid triangles even before deleting a. -/
theorem triangle_preselection (hf : ¬ HasDyadicCycle G) (hab : a ≠ b)
    (ha : G.degree a = 2) (hb : G.degree b = 2)
    (hd : ∀ z, z ≠ a → z ≠ b → 3 ≤ G.degree z)
    (hn : ∀ z, G.Adj a z → ¬ G.Adj b z) (ht : ¬ clearAt G a) :
    let K := G.induce {z | z ≠ a}
    2 ≤ K.minDegree ∧
    (degreeDeficit K ≤ 1 ∨ ∃ f, AdmissibleMatching K f ∧
      degreeDeficit K ≤ (terminalEdges K f).card + 1 ∧
      ∀ u v : {z : V // z ≠ a}, G.Adj a u.val → G.Adj a v.val → u ≠ v → f u ≠ v) := by
  let K := G.induce {z | z ≠ a}
  let b' : {z : V // z ≠ a} := ⟨b,hab.symm⟩
  let : Nonempty ↥({z : V | z ≠ a} : Set V) := ⟨b'⟩
  have hna : ¬G.Adj a b := fun he => ht (clear_of_adj ha he hn)
  unfold clearAt at ht
  push Not at ht
  obtain ⟨x,y,hx,hy,hxy⟩ := ht
  let u : {z : V // z ≠ a} := ⟨x,hx.ne.symm⟩
  let v : {z : V // z ≠ a} := ⟨y,hy.ne.symm⟩
  have huv : u ≠ v := fun e => hxy.ne (congrArg Subtype.val e)
  have huv' : K.Adj u v := hxy
  have hall (z : {z : V // z ≠ a}) (hz : G.Adj a z.val) : z = u ∨ z = v := by
    have hp : G.neighborFinset a = {x,y} := by
      symm
      refine Finset.eq_of_subset_of_card_le ?_ ?_
      · intro w hw
        rcases Finset.mem_insert.mp hw with h|h
        · exact (G.mem_neighborFinset a w).mpr (h.symm ▸ hx)
        · exact (G.mem_neighborFinset a w).mpr ((Finset.mem_singleton.mp h).symm ▸ hy)
      · rw [Finset.card_pair hxy.ne, G.card_neighborFinset_eq_degree, ha]
    have he : z.val = x ∨ z.val = y := by
      simpa [hp] using (G.mem_neighborFinset _ _).mpr hz
    exact he.imp (fun e => Subtype.ext e) (fun e => Subtype.ext e)
  have hmin : 2 ≤ K.minDegree := by
    apply K.le_minDegree_of_forall_le_degree
    intro z
    rw [degree_delete]
    by_cases e : z.val = b
    · have hdb : G.degree z.val = 2 := (congrArg (fun t => G.degree t) e).trans hb
      have hnb : ¬ G.Adj a z.val := by rw [e]; exact hna
      rw [hdb, ite_eq_right hnb]
    have := hd _ z.property e
    split <;> omega
  have hterm (z : {z : V // z ≠ a}) (hz : K.degree z = 2) : z = b' ∨ z = u ∨ z = v := by
    by_cases e : z.val = b
    · exact .inl (Subtype.ext e)
    right
    apply hall
    by_contra h
    have := hd _ z.property e
    rw [degree_delete, ite_eq_right h] at hz
    omega
  refine ⟨hmin,?_⟩
  rcases select_exits b' huv' (no_common hf huv hx hy) hmin hterm with h|⟨f,M,hc,he⟩
  · exact .inl h
  right
  refine ⟨f,M,hc,?_⟩
  intro z w hz hw hne
  rcases hall z hz with rfl | rfl <;> rcases hall w hw with rfl | rfl
  · exact (hne rfl).elim
  · exact he
  · exact fun e => he (e ▸ M.inv _)
  · exact (hne rfl).elim

end Triangle

section Eligibility

variable [Fintype V] [DecidableEq V] [DecidableRel G.Adj]

/-- After deleting any vertex of a cubic graph exactly three vertices
have degree two, all other vertices retaining degree three. -/
theorem cubic_deletion_stats (hcubic : ∀ v, G.degree v = 3) (r : V) :
    let K := G.induce {v | v ≠ r}
    2 ≤ K.minDegree ∧ degreeDeficit K = 3 := by
  let K := G.induce {v | v ≠ r}
  obtain ⟨u,hu⟩ := (G.degree_pos_iff_exists_adj r).mp (by rw [hcubic]; decide)
  let : Nonempty ↥({v : V | v ≠ r} : Set V) := ⟨⟨u,hu.ne.symm⟩⟩
  have hd : 2 ≤ K.minDegree := by
    apply K.le_minDegree_of_forall_le_degree
    intro z
    rw [degree_delete,hcubic]
    split <;> decide
  have he : (Finset.univ.filter fun z => K.degree z = 2).image Subtype.val =
      G.neighborFinset r := by
    ext z
    rw [Finset.mem_image,G.mem_neighborFinset]
    constructor
    · rintro ⟨v,hv,rfl⟩
      have h := (Finset.mem_filter.mp hv).2
      rw [degree_delete,hcubic] at h
      split at h
      · assumption
      · contradiction
    · intro hz
      exact ⟨⟨z,hz.ne.symm⟩,Finset.mem_filter.mpr
        ⟨Finset.mem_univ _,terminal_degree hcubic _ hz⟩,rfl⟩
  have hcard := congrArg Finset.card he
  rw [Finset.card_image_of_injective _ Subtype.val_injective,
    G.card_neighborFinset_eq_degree,hcubic, ← degreeDeficit_eq_card hd] at hcard
  exact ⟨hd,hcard⟩

/-- The cubic case has a preselection saving at least all but one unit
of deficit in the graph with the chosen root removed. -/
theorem cubic_eligible [Nonempty V] (hcubic : ∀ v, G.degree v = 3)
    (hf : ¬ HasDyadicCycle G) :
    ∃ r : V, let K := G.induce {v | v ≠ r}
             2 ≤ K.minDegree ∧ ∃ f, AdmissibleMatching K f ∧
               degreeDeficit K ≤ (terminalEdges K f).card + 1 := by
  obtain ⟨r,f,M,hf'⟩ := exists_cubic_preselection hcubic hf
  obtain ⟨hd,he⟩ := cubic_deletion_stats hcubic r
  exact ⟨r,hd,f,M,he.le.trans (Nat.succ_le_succ hf')⟩

/-- In the two-terminal case, use G itself if a avoids triangles.
Otherwise delete a first. Either the resulting graph already has
deficit at most one or a matching achieves the required saving. -/
theorem two_terminal_eligible (hf : ¬ HasDyadicCycle G) (hab : a ≠ b)
    (ha : G.degree a = 2) (hb : G.degree b = 2)
    (hd : ∀ z, z ≠ a → z ≠ b → 3 ≤ G.degree z)
    (hn : ∀ z, G.Adj a z → ¬ G.Adj b z) :
    (clearAt G a ∧ 2 ≤ G.minDegree ∧ ∃ f, AdmissibleMatching G f ∧
      degreeDeficit G ≤ (terminalEdges G f).card + 1) ∨
    (¬ clearAt G a ∧
      let K := G.induce {z | z ≠ a}
      2 ≤ K.minDegree ∧ (degreeDeficit K ≤ 1 ∨ ∃ f, AdmissibleMatching K f ∧
        degreeDeficit K ≤ (terminalEdges K f).card + 1 ∧
        ∀ u v : {z : V // z ≠ a}, G.Adj a u.val → G.Adj a v.val → u ≠ v → f u ≠ v)) := by
  by_cases ht : clearAt G a
  · let : Nonempty V := ⟨a⟩
    have hmin : 2 ≤ G.minDegree := by
      apply G.le_minDegree_of_forall_le_degree
      intro z
      by_cases hza : z = a
      · subst z; exact ha.ge
      by_cases hzb : z = b
      · subst z; exact hb.ge
      exact le_trans (by decide : 2 ≤ 3) (hd z hza hzb)
    have hc : degreeDeficit G ≤ 2 := by
      rw [degreeDeficit_eq_card hmin]
      apply le_trans _ (Finset.card_pair hab).le
      apply Finset.card_le_card
      intro z hz
      have hdz := (Finset.mem_filter.mp hz).2
      by_contra h
      simp only [Finset.mem_insert,Finset.mem_singleton,not_or] at h
      have := hd z h.1 h.2
      omega
    obtain ⟨f,M,-,hm,-⟩ := select_one ha ht
    exact .inl ⟨ht,hmin,f,M,hc.trans (Nat.succ_le_succ hm)⟩
  exact .inr ⟨ht,triangle_preselection hf hab ha hb hd hn ht⟩

end Eligibility
end Erdos64.TerminalChoice
