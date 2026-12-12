module

public import Erdos64.BoundaryPath
public import Erdos64.MatchingQuotient

/-!
# Completing a piece with one edge

Adding a single missing edge to a smaller induced graph forces a simple
path one shorter than a power of two whenever this gives minimum degree
three. In particular, two possible exceptions in a bipartite piece
must have opposite colors. Removing them twice then forces a four-cycle,
so a proper bipartite piece with internal minimum degree two must
have at least three vertices of internal degree two.
-/

@[expose] public section

namespace Erdos64

variable {V : Type} {G : SimpleGraph V} {S : Set V} {a b : V}

namespace TerminalEdge

private def addEdge (G : SimpleGraph V) (hab : a ≠ b) : SimpleGraph V where
  Adj x y := G.Adj x y ∨ (x = a ∧ y = b) ∨ (x = b ∧ y = a)
  symm := ⟨by
    rintro x y (h | h | h)
    · exact .inl h.symm
    · exact .inr (.inr h.symm)
    · exact .inr (.inl h.symm)⟩
  loopless := ⟨by
    rintro x (h | h | h)
    · exact h.ne rfl
    · exact hab (h.1.symm.trans h.2)
    · exact hab (h.2.symm.trans h.1)⟩

private theorem unchanged (hab : a ≠ b) {x y : V} (p : (addEdge G hab).Walk x y)
    (hn : s(a,b) ∉ p.edges) : ∀ e ∈ p.edges, e ∈ G.edgeSet := by
  intro e
  induction e using Sym2.inductionOn with
  | _ u v =>
    intro he
    rcases p.adj_of_mem_edges he with h | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
    · exact h
    · exact (hn he).elim
    · exact (hn (by rwa [Sym2.eq_swap])).elim

/-- Cut the cycle at a specified unoriented edge. The path has the
prescribed orientation and omits that edge entirely. -/
theorem open_edge {u : V} {p : G.Walk u u} (hp : p.IsCycle) (he : s(a,b) ∈ p.edges) :
    ∃ q : G.Walk a b, q.IsPath ∧ q.length + 1 = p.length ∧ s(a,b) ∉ q.edges := by
  classical
  let h := p.fst_mem_support_of_mem_edges he
  let c := p.rotate a h
  have hc : c.IsCycle := hp.rotate h
  have hm : s(a,b) ∈ c.edges := (p.rotate_edges a h).mem_iff.mpr he
  have hb : b ∈ c.toSubgraph.neighborSet a := by
    apply (c.toSubgraph_adj_iff).mpr
    obtain ⟨i,hi,hi'⟩ := (c.mk_mem_edges_iff_exists).mp hm
    exact ⟨i,hi',hi⟩
  rw [hc.neighborSet_toSubgraph_endpoint, Set.mem_insert_iff, Set.mem_singleton_iff] at hb
  have hlen := hp.three_le_length
  have hl : c.length = p.length := p.length_rotate _ _
  have aux : ∃ q : G.Walk a b, q.IsPath ∧ q.length + 1 = p.length := by
    rcases hb with hs | hs
    · rw [hs]
      refine ⟨c.tail.reverse,hc.isPath_tail.reverse,?_⟩
      rw [SimpleGraph.Walk.length_reverse, c.length_tail, hl]
      omega
    · rw [hs]
      refine ⟨c.dropLast,hc.isPath_dropLast,?_⟩
      rw [c.length_dropLast,hl]
      omega
  obtain ⟨q,hq,hlen'⟩ := aux
  exact ⟨q,hq,hlen',fun hq' => by have := hq.length_eq_one_of_mem_edges hq'; omega⟩

private theorem forced (hab : a ≠ b) (hf : ¬ HasDyadicCycle G)
    (hc : HasDyadicCycle (addEdge G hab)) :
    ∃ (k : ℕ) (p : G.Walk a b), 2 ≤ k ∧ p.IsPath ∧ p.length + 1 = 2^k := by
  obtain ⟨k,u,p,hk,hp,hl⟩ := hc
  have he : s(a,b) ∈ p.edges := by
    by_contra hn
    exact hf ⟨k,u,p.transfer G (unchanged hab p hn),hk,hp.transfer _,
      (p.length_transfer _).trans hl⟩
  obtain ⟨q,hq,hql,hn⟩ := open_edge hp he
  exact ⟨k,q.transfer G (unchanged hab q hn),hk,hq.transfer _,
    by rw [SimpleGraph.Walk.length_transfer,hql,hl]⟩

variable [Fintype V]

private theorem internal (G : SimpleGraph V) (x : S) :
    (S ∩ G.neighborSet x.val).ncard ≤ ((G.induce S).neighborSet x).ncard := by
  classical
  let f : (S ∩ G.neighborSet x.val : Set V) → (G.induce S).neighborSet x :=
    fun y => ⟨⟨y.val,y.property.1⟩,y.property.2⟩
  have hi : Function.Injective f :=
    fun _ _ h => Subtype.ext (congrArg (fun z : S => z.val) (congrArg Subtype.val h))
  simpa only [Set.fintypeCard_eq_ncard] using Fintype.card_le_of_injective f hi

private theorem degree (hab : a ≠ b) (hna : ¬ G.Adj a b)
    (h2 : ∀ x, 2 ≤ (G.neighborSet x).ncard)
    (h3 : ∀ x, x ≠ a → x ≠ b → 3 ≤ (G.neighborSet x).ncard)
    [DecidableRel (addEdge G hab).Adj] (x : V) : 3 ≤ (addEdge G hab).degree x := by
  rw [← SimpleGraph.ncard_neighborSet]
  have le (y : V) (hxy : ¬ G.Adj x y) (he : (addEdge G hab).Adj x y) :
      3 ≤ ((addEdge G hab).neighborSet x).ncard := by
    have hy : y ∉ G.neighborSet x := hxy
    have hc : 3 ≤ (insert y (G.neighborSet x)).ncard := by
      rw [Set.ncard_insert_of_notMem hy]
      exact Nat.succ_le_succ (h2 x)
    refine hc.trans (Set.ncard_le_ncard ?_)
    intro z hz
    rcases Set.mem_insert_iff.mp hz with rfl | h
    · exact he
    · exact Or.inl h
  by_cases ha : x = a
  · subst x
    exact le b hna (.inr (.inl ⟨rfl,rfl⟩))
  by_cases hb : x = b
  · subst x
    exact le a (fun h => hna h.symm) (.inr (.inr ⟨rfl,rfl⟩))
  exact (h3 x ha hb).trans (Set.ncard_le_ncard (fun _ h => Or.inl h))

end TerminalEdge

variable [Fintype V]

open TerminalEdge in
/-- A missing edge between two possible degree-two vertices of a strictly
smaller piece forces a simple path of length one less than a power of two,
entirely within the piece. -/
theorem CounterexampleOrderMinimal.terminal_path_add_one
    (hmin : CounterexampleOrderMinimal G) (hf : ¬ HasDyadicCycle G)
    (hproper : S ≠ Set.univ) (ha : a ∈ S) (hb : b ∈ S) (hab : a ≠ b)
    (hna : ¬ G.Adj a b) (h2 : ∀ x ∈ S, 2 ≤ (S ∩ G.neighborSet x).ncard)
    (h3 : ∀ x ∈ S, x ≠ a → x ≠ b → 3 ≤ (S ∩ G.neighborSet x).ncard) :
    ∃ (k : ℕ) (p : G.Walk a b), 2 ≤ k ∧ p.IsPath ∧ p.length + 1 = 2^k ∧
      ∀ z ∈ p.support, z ∈ S := by
  classical
  let x : S := ⟨a,ha⟩
  let y : S := ⟨b,hb⟩
  have hxy : x ≠ y := fun h => hab (congrArg Subtype.val h)
  let : Nonempty S := ⟨x⟩
  let e := SimpleGraph.Embedding.induce (G := G) S
  have hfree : ¬ HasDyadicCycle (G.induce S) := by
    rintro ⟨k,v,p,hk,hp,hl⟩
    exact hf ⟨k,e.toHom v,p.map e.toHom,hk,hp.map e.injective,by simpa using hl⟩
  have hc : HasDyadicCycle (addEdge (G.induce S) hxy) := by
    by_contra hn
    have hsmall : Fintype.card S < Fintype.card V := by
      simpa only [Set.fintypeCard_eq_ncard, Nat.card_eq_fintype_card] using
        Set.ncard_lt_card hproper
    apply hsmall.not_ge (hmin _ _ ?_ hn)
    apply SimpleGraph.le_minDegree_of_forall_le_degree
    apply degree hxy (show ¬ (G.induce S).Adj x y from hna)
    · exact fun z => (h2 _ z.property).trans (internal G z)
    · intro z hzx hzy
      exact (h3 _ z.property (fun h => hzx (Subtype.ext h))
        (fun h => hzy (Subtype.ext h))).trans (internal G z)
  obtain ⟨k,p,hk,hp,hl⟩ := forced hxy hfree hc
  change ∃ (k : ℕ) (p : G.Walk (e.toHom x) (e.toHom y)), 2 ≤ k ∧ p.IsPath ∧
    p.length + 1 = 2^k ∧ ∀ z ∈ p.support, z ∈ S
  refine ⟨k,p.map e.toHom,hk,hp.map e.injective,by simpa using hl,?_⟩
  intro z hz
  rw [SimpleGraph.Walk.support_map, List.mem_map] at hz
  obtain ⟨w,_,rfl⟩ := hz
  exact w.property


/-- Two distinct possible degree-two vertices in a properly two-colored
piece must have opposite colors. -/
theorem CounterexampleOrderMinimal.terminals_opposite
    (hmin : CounterexampleOrderMinimal G) (hf : ¬ HasDyadicCycle G)
    (hproper : S ≠ Set.univ) (ha : a ∈ S) (hb : b ∈ S) (hab : a ≠ b)
    (h2 : ∀ x ∈ S, 2 ≤ (S ∩ G.neighborSet x).ncard)
    (h3 : ∀ x ∈ S, x ≠ a → x ≠ b → 3 ≤ (S ∩ G.neighborSet x).ncard)
    (c : V → Bool) (hc : ∀ x ∈ S, ∀ y ∈ S, G.Adj x y → c x ≠ c y) : c a ≠ c b := by
  intro heq
  have hna : ¬ G.Adj a b := fun e => hc _ ha _ hb e heq
  obtain ⟨k,p,hk,_,hl,hs⟩ := hmin.terminal_path_add_one hf hproper ha hb hab hna h2 h3
  have hpar := (BoundaryPath.color_iff_even c hc p hs).mp heq
  cases k with
  | zero => omega
  | succ i => rw [pow_succ] at hl; omega

/-- Even a single possible degree-two vertex is impossible in a
bipartite piece. A two-edge path from it supplies a second vertex in
its part. No assumption is made about the rest of the ambient graph. -/
theorem CounterexampleOrderMinimal.no_bipartite_one_terminal
    (hmin : CounterexampleOrderMinimal G) (hf : ¬ HasDyadicCycle G)
    (hproper : S ≠ Set.univ) (ha : a ∈ S)
    (h2 : ∀ x ∈ S, 2 ≤ (S ∩ G.neighborSet x).ncard)
    (h3 : ∀ x ∈ S, x ≠ a → 3 ≤ (S ∩ G.neighborSet x).ncard)
    (c : V → Bool) (hc : ∀ x ∈ S, ∀ y ∈ S, G.Adj x y → c x ≠ c y) : False := by
  obtain ⟨x,⟨hx,hax⟩,_⟩ := (Set.one_lt_ncard (Set.toFinite _)).mp (h2 a ha)
  obtain ⟨y,⟨hy,hxy⟩,z,⟨hz,hxz⟩,hyz⟩ :=
    (Set.one_lt_ncard (Set.toFinite _)).mp (h2 x hx)
  have hb : ∃ b ∈ S, a ≠ b ∧ G.Adj x b := by
    by_cases he : a = y
    · exact ⟨z,hz,he.symm ▸ hyz,hxz⟩
    · exact ⟨y,hy,he,hxy⟩
  obtain ⟨b,hb,hab,hxb⟩ := hb
  have h1 := hc a ha x hx hax
  have h2' := hc x hx b hb hxb
  apply hmin.terminals_opposite hf hproper ha hb hab h2 (fun v hv h _ => h3 v hv h) c hc
  cases hca : c a <;> cases hcx : c x <;> cases hcb : c b <;> simp_all


namespace TerminalEdge

/-- The piece with both possible exceptions removed. -/
private def rest (S : Set V) (a b : V) : Set V := {x | x ∈ S ∧ x ≠ a ∧ x ≠ b}

/-- Retained vertices that were incident to at least one removed vertex. -/
private def contacts (G : SimpleGraph V) (S : Set V) (a b : V) : Set V :=
  {x | x ∈ rest S a b ∧ (G.Adj x a ∨ G.Adj x b)}

private theorem same {x y z : Bool} (h1 : x ≠ y) (h2 : y ≠ z) : x = z := by
  cases x <;> cases y <;> cases z <;> simp_all

omit [Fintype V] in
private theorem no_common {c : V → Bool}
    (ha : a ∈ S) (hb : b ∈ S)
    (hc : ∀ x ∈ S, ∀ y ∈ S, G.Adj x y → c x ≠ c y) (hop : c a ≠ c b)
    {x : V} (hx : x ∈ S) (hxa : G.Adj x a) (hxb : G.Adj x b) : False :=
  hop (same (hc a ha x hx hxa.symm) (hc x hx b hb hxb))

/-- Opposite colors guarantee that deleting the pair costs each remaining
vertex at most one incident edge. -/
private theorem retained
    (ha : a ∈ S) (hb : b ∈ S)
    (h3 : ∀ x ∈ S, x ≠ a → x ≠ b → 3 ≤ (S ∩ G.neighborSet x).ncard)
    (c : V → Bool) (hc : ∀ x ∈ S, ∀ y ∈ S, G.Adj x y → c x ≠ c y) (hop : c a ≠ c b) :
    (∀ x ∈ rest S a b, 2 ≤ (rest S a b ∩ G.neighborSet x).ncard) ∧
    (∀ x ∈ rest S a b, x ∉ contacts G S a b → 3 ≤ (rest S a b ∩ G.neighborSet x).ncard) := by
  constructor
  · rintro x ⟨hx,hxa,hxb⟩
    have hl := h3 x hx hxa hxb
    have hkeep : ∃ v, S ∩ G.neighborSet x ⊆ insert v (rest S a b ∩ G.neighborSet x) := by
      by_cases h : G.Adj x a
      · refine ⟨a, ?_⟩
        rintro y ⟨hy, hadj⟩
        by_cases he : y = a
        · exact Set.mem_insert_iff.mpr (.inl he)
        have hne : y ≠ b := by
          rintro rfl
          exact no_common ha hb hc hop hx h hadj
        exact Set.mem_insert_of_mem _ ⟨⟨hy, he, hne⟩, hadj⟩
      · refine ⟨b, ?_⟩
        rintro y ⟨hy, hadj⟩
        by_cases he : y = b
        · exact Set.mem_insert_iff.mpr (.inl he)
        have hne : y ≠ a := by rintro rfl; exact h hadj
        exact Set.mem_insert_of_mem _ ⟨⟨hy, hne, he⟩, hadj⟩
    obtain ⟨v, hv⟩ := hkeep
    have h := hl.trans ((Set.ncard_le_ncard hv).trans (Set.ncard_insert_le v _))
    omega
  · intro x hx hn
    refine (h3 x hx.1 hx.2.1 hx.2.2).trans (Set.ncard_le_ncard ?_)
    rintro y ⟨hy,hadj⟩
    have hya : y ≠ a := by rintro rfl; exact hn ⟨hx, .inl hadj⟩
    have hyb : y ≠ b := by rintro rfl; exact hn ⟨hx, .inr hadj⟩
    exact ⟨⟨hy, hya, hyb⟩, hadj⟩

/-- If there were three or more contacts, a forced path of even length
would join two contacts at the same terminal. This terminal then closes
the path to a forbidden dyadic cycle in the original graph. -/
private theorem few_contacts
    (hmin : CounterexampleOrderMinimal G) (hf : ¬ HasDyadicCycle G)
    (ha : a ∈ S) (hb : b ∈ S) (hab : a ≠ b)
    (h3 : ∀ x ∈ S, x ≠ a → x ≠ b → 3 ≤ (S ∩ G.neighborSet x).ncard)
    (c : V → Bool) (hc : ∀ x ∈ S, ∀ y ∈ S, G.Adj x y → c x ≠ c y) (hop : c a ≠ c b) :
    (contacts G S a b).ncard ≤ 2 := by
  by_contra! h
  have na : a ∉ rest S a b := fun ht => ht.2.1 rfl
  have nb : b ∉ rest S a b := fun ht => ht.2.2 rfl
  have hout : 2 ≤ (rest S a b)ᶜ.ncard :=
    (Set.one_lt_ncard (Set.toFinite _)).mpr ⟨a, na, b, nb, hab⟩
  obtain ⟨h2',h3'⟩ := retained ha hb h3 c hc hop
  obtain ⟨k,x,y,p,hk,hxy,hx,hy,hp,hl,hs⟩ := hmin.prescribed_boundary_path hf
    (rest S a b) (contacts G S a b) hout (fun _ h => h.1) h (fun x h => h2' x h.1) h3'
  have link : BoundaryPath.Link G (rest S a b) x y := ⟨k,p,hk,hp,hl,hs⟩
  have he := link.same_color c (fun r hr s hs => hc _ hr.1 _ hs.1)
  have nxa (hxa : G.Adj x a) (hyb : G.Adj y b) : False :=
    hop (same (hc a ha x hx.1.1 hxa.symm) (he.symm ▸ hc y hy.1.1 b hb hyb))
  have nxb (hxb : G.Adj x b) (hya : G.Adj y a) : False :=
    hop (same (hc a ha y hy.1.1 hya.symm) (he ▸ hc x hx.1.1 b hb hxb))
  rcases hx.2 with hxa | hxb <;> rcases hy.2 with hya | hyb
  · exact BoundaryPath.not_link_of_common_exterior hf hxy na hxa hya link
  · exact nxa hxa hyb
  · exact nxb hxb hya
  · exact BoundaryPath.not_link_of_common_exterior hf hxy nb hxb hyb link

private theorem has_other (ha : a ∈ S)
    (h2 : ∀ x ∈ S, 2 ≤ (S ∩ G.neighborSet x).ncard) (b : V) :
    ∃ x ∈ S, x ≠ b ∧ G.Adj x a := by
  obtain ⟨x,⟨hx,hax⟩,y,⟨hy,hay⟩,hxy⟩ :=
    (Set.one_lt_ncard (Set.toFinite _)).mp (h2 a ha)
  by_cases h : x = b
  · exact ⟨y, hy, h ▸ hxy.symm, (show G.Adj a y from hay).symm⟩
  · exact ⟨x, hx, h, (show G.Adj a x from hax).symm⟩

/-- There must be exactly two contacts, one from each terminal. This
forces the terminals to be adjacent. The only new deficits after their
removal are at those two contacts. -/
private theorem reduce_pair
    (hmin : CounterexampleOrderMinimal G) (hf : ¬ HasDyadicCycle G)
    (hproper : S ≠ Set.univ) (ha : a ∈ S) (hb : b ∈ S) (hab : a ≠ b)
    (h2 : ∀ x ∈ S, 2 ≤ (S ∩ G.neighborSet x).ncard)
    (h3 : ∀ x ∈ S, x ≠ a → x ≠ b → 3 ≤ (S ∩ G.neighborSet x).ncard)
    (c : V → Bool) (hc : ∀ x ∈ S, ∀ y ∈ S, G.Adj x y → c x ≠ c y) :
    G.Adj a b ∧ ∃ x ∈ rest S a b, ∃ y ∈ rest S a b, x ≠ y ∧ G.Adj x a ∧ G.Adj y b ∧
      (∀ z ∈ rest S a b, 2 ≤ (rest S a b ∩ G.neighborSet z).ncard) ∧
      (∀ z ∈ rest S a b, z ≠ x → z ≠ y → 3 ≤ (rest S a b ∩ G.neighborSet z).ncard) := by
  have hop := hmin.terminals_opposite hf hproper ha hb hab h2 h3 c hc
  have hsmall := few_contacts hmin hf ha hb hab h3 c hc hop
  obtain ⟨x,hx,hxb,hxa⟩ := has_other ha h2 b
  obtain ⟨y,hy,hya,hyb⟩ := has_other hb h2 a
  have hx' : x ∈ rest S a b := ⟨hx,hxa.ne,hxb⟩
  have hy' : y ∈ rest S a b := ⟨hy,hya,hyb.ne⟩
  have hxy : x ≠ y := by
    rintro rfl
    exact no_common ha hb hc hop hx hxa hyb
  have he : {x,y} = contacts G S a b := by
    refine Set.eq_of_subset_of_ncard_le ?_ ?_ (Set.toFinite _)
    · exact Set.pair_subset ⟨hx',.inl hxa⟩ ⟨hy',.inr hyb⟩
    · rwa [Set.ncard_pair hxy]
  obtain ⟨h2',h3'⟩ := retained ha hb h3 c hc hop
  refine ⟨?_, x, hx', y, hy', hxy, hxa, hyb, h2', ?_⟩
  · obtain ⟨z,hz,hzx,hza⟩ := has_other ha h2 x
    by_contra hna
    have hzb : z ≠ b := by rintro rfl; exact hna hza.symm
    have hz' : z ∈ contacts G S a b := ⟨⟨hz,hza.ne,hzb⟩, .inl hza⟩
    rw [← he, Set.mem_insert_iff, Set.mem_singleton_iff] at hz'
    have hzy := hz'.resolve_left hzx
    exact no_common ha hb hc hop hy (hzy ▸ hza) hyb
  · intro z hz hzx hzy
    apply h3' z hz
    rw [← he, Set.mem_insert_iff, Set.mem_singleton_iff]
    exact fun h => h.elim hzx hzy

end TerminalEdge

open TerminalEdge in
/-- No proper bipartite piece of a smallest counterexample has internal
minimum degree at least two with all but at most two vertices of internal
degree at least three. The possible exceptions may coincide. -/
theorem CounterexampleOrderMinimal.no_bipartite_two_terminals
    (hmin : CounterexampleOrderMinimal G) (hf : ¬ HasDyadicCycle G)
    (hproper : S ≠ Set.univ) (ha : a ∈ S) (hb : b ∈ S)
    (h2 : ∀ x ∈ S, 2 ≤ (S ∩ G.neighborSet x).ncard)
    (h3 : ∀ x ∈ S, x ≠ a → x ≠ b → 3 ≤ (S ∩ G.neighborSet x).ncard)
    (c : V → Bool) (hc : ∀ x ∈ S, ∀ y ∈ S, G.Adj x y → c x ≠ c y) : False := by
  by_cases hab : a = b
  · subst b
    exact hmin.no_bipartite_one_terminal hf hproper ha h2 (fun x hx h => h3 x hx h h) c hc
  obtain ⟨hadj,x,hx,y,hy,hxy,hxa,hyb,h2',h3'⟩ :=
    reduce_pair hmin hf hproper ha hb hab h2 h3 c hc
  have hp : rest S a b ≠ Set.univ := fun h =>
    (show a ∉ rest S a b from fun hm => hm.2.1 rfl) (by rw [h]; exact Set.mem_univ _)
  have hxy' := (reduce_pair hmin hf hp hx hy hxy h2' h3' c
    (fun r hr s hs => hc r hr.1 s hs.1)).1
  -- The two forced adjacencies close x-a-b-y-x, a forbidden four-cycle.
  exact hx.2.2 (commonNeighbor_unique_of_no_dyadic hf (Ne.symm hy.2.1)
    hxa.symm hxy'.symm hadj hyb)

end Erdos64
