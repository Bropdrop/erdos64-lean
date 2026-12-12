module

public import Erdos64.PathIntersection

/-!
# Paths forced by contracting one side of a cut

Contract all vertices outside a set S to a single vertex. If at least
three vertices inside S have neighbors outside and each of these vertices
retains two neighbors inside S, this preserves minimum degree at least
three. Two exterior vertices suffice for the order to decrease. Opening
the resulting simple cycle at the contracted vertex gives a simple path
in S of length two less than a power of two.
-/

@[expose] public section

namespace Erdos64

variable {V : Type} {G : SimpleGraph V} {S : Set V} {u : V}

/-- Vertices of S adjacent to at least one vertex outside S. -/
def innerBoundary (G : SimpleGraph V) (S : Set V) : Set V :=
  {x | x ∈ S ∧ ∃ y, y ∉ S ∧ G.Adj x y}

namespace BoundaryPath

private abbrev Side (S : Set V) (u : V) := ↥(insert u S)

private def center (S : Set V) (u : V) : Side S u := ⟨u, Set.mem_insert u S⟩

private def inside (u : V) {x : V} (hx : x ∈ S) : Side S u :=
  ⟨x, Set.mem_insert_of_mem u hx⟩

private theorem mem_side {x : Side S u} (hx : x ≠ center S u) : x.val ∈ S :=
  (Set.mem_insert_iff.mp x.property).resolve_left (fun h => hx (Subtype.ext h))

variable {A : Set V}

/-- Add a single vertex, represented by u, with prescribed neighborhood A.
For the boundary specialization this is the exterior contraction. -/
private def contract (G : SimpleGraph V) (S A : Set V) (u : V) : SimpleGraph (Side S u) where
  Adj x y := x ≠ y ∧ ((x ≠ center S u ∧ y ≠ center S u ∧ G.Adj x.val y.val) ∨
    (x = center S u ∧ y.val ∈ A) ∨ (y = center S u ∧ x.val ∈ A))
  symm := ⟨by
    rintro x y ⟨hne, h | h | h⟩
    · exact ⟨hne.symm, Or.inl ⟨h.2.1, h.1, h.2.2.symm⟩⟩
    · exact ⟨hne.symm, Or.inr (Or.inr h)⟩
    · exact ⟨hne.symm, Or.inr (Or.inl h)⟩⟩
  loopless := ⟨fun _ h => h.1 rfl⟩

private theorem at_center {x : Side S u}
    (h : (contract G S A u).Adj (center S u) x) : x.val ∈ A := by
  rcases h.2 with ha | ha | ha
  · exact (ha.1 rfl).elim
  · exact ha.2
  · exact (h.ne ha.1.symm).elim

private theorem away_edges {x y : Side S u} (p : (contract G S A u).Walk x y)
    (h : center S u ∉ p.support) :
    ∀ e ∈ p.edges, e ∈ (G.induce (insert u S)).edgeSet := by
  intro e
  induction e using Sym2.inductionOn with
  | _ a b =>
    intro he
    rcases (p.adj_of_mem_edges he).2 with ha | ha | ha
    · exact ha.2.2
    · exact (h (ha.1 ▸ p.fst_mem_support_of_mem_edges he)).elim
    · exact (h (ha.1 ▸ p.snd_mem_support_of_mem_edges he)).elim

section Degrees

variable [Fintype V]

private theorem smaller [Fintype (Side S u)] (hu : u ∉ S) (hout : 2 ≤ Sᶜ.ncard) :
    Fintype.card (Side S u) < Fintype.card V := by
  have h := S.ncard_add_ncard_compl
  rw [Nat.card_eq_fintype_card] at h
  rw [Set.fintypeCard_eq_ncard, Set.ncard_insert_of_notMem hu]
  omega

private theorem center_degree [Fintype (Side S u)] [DecidableRel (contract G S A u).Adj]
    (hu : u ∉ S) (hsub : A ⊆ S) (hb : 3 ≤ A.ncard) :
    3 ≤ (contract G S A u).degree (center S u) := by
  classical
  let f : A → (contract G S A u).neighborSet (center S u) :=
    fun x => ⟨inside u (hsub x.property), (show (contract G S A u).Adj _ _ from
      ⟨fun e => hu ((show u = x.val from congrArg Subtype.val e) ▸ hsub x.property),
        Or.inr (Or.inl ⟨rfl, x.property⟩)⟩)⟩
  have hi : Function.Injective f := by
    intro x y h
    exact Subtype.ext (congrArg (fun w : Side S u => w.val) (congrArg Subtype.val h))
  have hc := Fintype.card_le_of_injective f hi
  rw [Set.fintypeCard_eq_ncard, SimpleGraph.card_neighborSet_eq_degree] at hc
  exact hb.trans hc

private theorem inside_degree [Fintype (Side S u)] [DecidableRel (contract G S A u).Adj]
    (hu : u ∉ S)
    (hin : ∀ x ∈ A, 2 ≤ (S ∩ G.neighborSet x).ncard)
    (hoff : ∀ x ∈ S, x ∉ A → 3 ≤ (S ∩ G.neighborSet x).ncard)
    (x : Side S u) (hx : x ≠ center S u) : 3 ≤ (contract G S A u).degree x := by
  classical
  let T := S ∩ G.neighborSet x.val
  let f : T → Side S u := fun y => inside u y.property.1
  have hi : Function.Injective f :=
    fun _ _ h => Subtype.ext (congrArg (fun w : Side S u => w.val) h)
  have hn (y : T) : f y ≠ center S u :=
    fun h => hu ((show y.val = u from congrArg Subtype.val h) ▸ y.property.1)
  let N := Finset.univ.image f
  have hcard : N.card = T.ncard := by
    rw [show N = Finset.univ.image f by rfl, Finset.card_image_of_injective _ hi,
      Finset.card_univ, Set.fintypeCard_eq_ncard]
  have hsub : N ⊆ (contract G S A u).neighborFinset x := by
    intro w hw
    obtain ⟨y, _, rfl⟩ := Finset.mem_image.mp hw
    apply (SimpleGraph.mem_neighborFinset ..).mpr
    have hy : G.Adj x.val y.val := y.property.2
    exact ⟨fun e => hy.ne (congrArg Subtype.val e), .inl ⟨hx, hn y, hy⟩⟩
  rw [← SimpleGraph.card_neighborFinset_eq_degree]
  by_cases h : x.val ∈ A
  · have hnew : center S u ∉ N := by
      intro he
      obtain ⟨y, _, hy⟩ := Finset.mem_image.mp he
      exact hn y hy
    have hbound : 3 ≤ (insert (center S u) N).card := by
      rw [Finset.card_insert_of_notMem hnew, hcard]
      exact Nat.succ_le_succ (hin _ h)
    exact hbound.trans (Finset.card_le_card (Finset.insert_subset
      ((SimpleGraph.mem_neighborFinset ..).mpr ⟨hx, .inr (.inr ⟨rfl,h⟩)⟩) hsub))
  · have hbound : 3 ≤ N.card := by rw [hcard]; exact hoff _ (mem_side hx) h
    exact hbound.trans (Finset.card_le_card hsub)

end Degrees

/-- A cycle avoiding the representative maps back unchanged. -/
private theorem rooted (hf : ¬ HasDyadicCycle G) (hc : HasDyadicCycle (contract G S A u)) :
    ∃ (k : ℕ) (p : (contract G S A u).Walk (center S u) (center S u)),
      2 ≤ k ∧ p.IsCycle ∧ p.length = 2^k := by
  classical
  obtain ⟨k,x,p,hk,hp,hl⟩ := hc
  have hm : center S u ∈ p.support := by
    by_contra he
    let e := SimpleGraph.Embedding.induce (G := G) (insert u S)
    let q := (p.transfer _ (away_edges p he)).map e.toHom
    exact hf ⟨k, e.toHom x, q, hk, (hp.transfer (away_edges p he)).map e.injective,
      by simpa [q] using hl⟩
  exact ⟨k, p.rotate _ hm, hk, hp.rotate hm, by simpa using hl⟩

/-- Delete the two incidences at the representative. All remaining
vertices are in S, so the original adjacency relation suffices. -/
private theorem open_cycle
    {p : (contract G S A u).Walk (center S u) (center S u)} (hp : p.IsCycle) :
    ∃ (x y : V) (q : G.Walk x y), x ≠ y ∧ x ∈ A ∧ y ∈ A ∧
      q.IsPath ∧ q.length + 2 = p.length ∧ ∀ z ∈ q.support, z ∈ S := by
  let t := p.tail.reverse
  have ht : t.IsPath := hp.isPath_tail.reverse
  have hl : t.length = p.length - 1 := by simp [t]
  have hg := hp.three_le_length
  have hn : ¬ t.Nil := fun h => by have := h.length_eq_zero; omega
  have hx := at_center (t.adj_snd hn)
  have hy := at_center (p.adj_snd hp.not_nil)
  have he : center S u ∉ t.tail.support := by
    rw [t.support_tail_of_not_nil hn]
    have h := ht.support_nodup
    rw [← t.cons_tail_support, List.nodup_cons] at h
    exact h.1
  have hxy : t.snd ≠ p.snd := by
    intro h
    have h0 := (ht.tail.nil_iff_eq.mpr h).length_eq_zero
    rw [t.length_tail] at h0
    omega
  let e := SimpleGraph.Embedding.induce (G := G) (insert u S)
  let q := (t.tail.transfer _ (away_edges _ he)).map e.toHom
  refine ⟨e.toHom t.snd, e.toHom p.snd, q, fun h => hxy (Subtype.ext h), hx, hy,
    (ht.tail.transfer (away_edges _ he)).map e.injective, ?_, ?_⟩
  · unfold q
    rw [SimpleGraph.Walk.length_map, SimpleGraph.Walk.length_transfer, t.length_tail]
    omega
  · intro z hz
    unfold q at hz
    rw [SimpleGraph.Walk.support_map, SimpleGraph.Walk.support_transfer, List.mem_map] at hz
    obtain ⟨w, hw, rfl⟩ := hz
    exact mem_side (x := w) (fun h => he (h ▸ hw))

end BoundaryPath

variable [Fintype V]

open BoundaryPath in
/-- Prescribe any set A of at least three vertices in S. Vertices in A
need two neighbors within S, and all others need three. The prescribed
vertices need not be incident to any crossing edges. -/
theorem CounterexampleOrderMinimal.prescribed_boundary_path
    (hmin : CounterexampleOrderMinimal G) (hf : ¬ HasDyadicCycle G) (S A : Set V)
    (hout : 2 ≤ Sᶜ.ncard) (hsub : A ⊆ S) (hb : 3 ≤ A.ncard)
    (hin : ∀ x ∈ A, 2 ≤ (S ∩ G.neighborSet x).ncard)
    (hoff : ∀ x ∈ S, x ∉ A → 3 ≤ (S ∩ G.neighborSet x).ncard) :
    ∃ (k : ℕ) (x y : V) (p : G.Walk x y), 2 ≤ k ∧ x ≠ y ∧ x ∈ A ∧
      y ∈ A ∧ p.IsPath ∧ p.length + 2 = 2^k ∧ ∀ z ∈ p.support, z ∈ S := by
  classical
  obtain ⟨u, hu⟩ := (Set.ncard_pos (Set.toFinite _)).mp (show 0 < Sᶜ.ncard by omega)
  change u ∉ S at hu
  let : Nonempty (Side S u) := ⟨center S u⟩
  have hdeg : 3 ≤ (contract G S A u).minDegree := by
    apply SimpleGraph.le_minDegree_of_forall_le_degree
    intro x
    by_cases hx : x = center S u
    · rw [hx]
      exact center_degree hu hsub hb
    exact inside_degree hu hin hoff x hx
  have hc : HasDyadicCycle (contract G S A u) := by
    by_contra hn
    exact (smaller hu hout).not_ge (hmin _ _ hdeg hn)
  obtain ⟨k, p, hk, hp, hl⟩ := rooted hf hc
  obtain ⟨x,y,q,hxy,hx,hy,hq,hlen,hs⟩ := open_cycle hp
  exact ⟨k,x,y,q,hk,hxy,hx,hy,hq,hlen.trans hl,hs⟩

variable [DecidableRel G.Adj]

/-- A path in S joining distinct boundary vertices, of length 2^k − 2.
There is no upper bound on how many edges cross the cut at a vertex.
Only boundary vertices on the retained side need two internal neighbors. -/
theorem CounterexampleOrderMinimal.boundary_path
    (hmin : CounterexampleOrderMinimal G) (hd : 3 ≤ G.minDegree)
    (hf : ¬ HasDyadicCycle G) (S : Set V)
    (hout : 2 ≤ Sᶜ.ncard) (hb : 3 ≤ (innerBoundary G S).ncard)
    (hin : ∀ x ∈ innerBoundary G S, ∃ y ∈ S, ∃ z ∈ S, y ≠ z ∧ G.Adj x y ∧ G.Adj x z) :
    ∃ (k : ℕ) (x y : V) (p : G.Walk x y), 2 ≤ k ∧ x ≠ y ∧ x ∈ innerBoundary G S ∧
      y ∈ innerBoundary G S ∧ p.IsPath ∧ p.length + 2 = 2^k ∧ ∀ z ∈ p.support, z ∈ S := by
  apply hmin.prescribed_boundary_path hf S (innerBoundary G S) hout (fun _ h => h.1) hb
  · intro x hx
    obtain ⟨y,hy,z,hz,hyz,hxy,hxz⟩ := hin x hx
    exact (Set.one_lt_ncard (Set.toFinite _)).mpr ⟨y, ⟨hy,hxy⟩, z, ⟨hz,hxz⟩, hyz⟩
  · intro x hx hn
    have hs : G.neighborSet x ⊆ S := by
      intro y hy
      by_contra he
      exact hn ⟨hx, y, he, hy⟩
    rw [Set.inter_eq_self_of_subset_right hs, G.ncard_neighborSet]
    exact hd.trans (G.minDegree_le_degree x)

/-- In particular, it suffices for each vertex of S to have at most
one neighbor outside S. The exterior vertices require no such condition. -/
theorem CounterexampleOrderMinimal.boundary_path_of_unique
    (hmin : CounterexampleOrderMinimal G) (hd : 3 ≤ G.minDegree)
    (hf : ¬ HasDyadicCycle G) (S : Set V)
    (hout : 2 ≤ Sᶜ.ncard) (hb : 3 ≤ (innerBoundary G S).ncard)
    (huniq : ∀ x ∈ S, ∀ u ∉ S, ∀ v ∉ S, G.Adj x u → G.Adj x v → u = v) :
    ∃ (k : ℕ) (x y : V) (p : G.Walk x y), 2 ≤ k ∧ x ≠ y ∧ x ∈ innerBoundary G S ∧
      y ∈ innerBoundary G S ∧ p.IsPath ∧ p.length + 2 = 2^k ∧ ∀ z ∈ p.support, z ∈ S := by
  classical
  apply hmin.boundary_path hd hf S hout hb
  rintro x ⟨hx,u,hu,hxu⟩
  have hc : 1 < ((G.neighborFinset x).erase u).card := by
    rw [Finset.card_erase_of_mem ((G.mem_neighborFinset _ _).mpr hxu),
      G.card_neighborFinset_eq_degree]
    have := hd.trans (G.minDegree_le_degree x)
    omega
  obtain ⟨y,hy,z,hz,hyz⟩ := Finset.one_lt_card.mp hc
  rw [Finset.mem_erase, G.mem_neighborFinset] at hy hz
  exact ⟨y, by_contra fun h => hy.1 (huniq x hx y h u hu hy.2 hxu),
    z, by_contra fun h => hz.1 (huniq x hx z h u hu hz.2 hxu), hyz, hy.2, hz.2⟩


namespace BoundaryPath

variable {a b : V}

/-- A path in S whose length is two less than a power of two. -/
def Link (G : SimpleGraph V) (S : Set V) (a b : V) : Prop :=
  ∃ (k : ℕ) (p : G.Walk a b), 2 ≤ k ∧ p.IsPath ∧ p.length + 2 = 2^k ∧
    ∀ z ∈ p.support, z ∈ S

omit [Fintype V] [DecidableRel G.Adj] in
theorem Link.symm (h : Link G S a b) : Link G S b a := by
  obtain ⟨k,p,hk,hp,hl,hs⟩ := h
  exact ⟨k,p.reverse,hk,hp.reverse,by rwa [p.length_reverse],
    fun z hz => hs z (by simpa using hz)⟩

omit [Fintype V] [DecidableRel G.Adj] in
/-- An outside common neighbor closes every such path to a dyadic cycle. -/
theorem not_link_of_common_exterior (hf : ¬ HasDyadicCycle G) (hab : a ≠ b)
    (hu : u ∉ S) (ha : G.Adj a u) (hb : G.Adj b u) : ¬ Link G S a b := by
  rintro ⟨k,p,hk,hp,hl,hs⟩
  let q : G.Walk a b := .cons ha (.cons hb.symm .nil)
  have hq : q.IsPath := by simp [q, SimpleGraph.Walk.isPath_def, ha.ne, hb.ne.symm, hab]
  obtain ⟨x,hxa,hxb,hxp,hxq⟩ := path_conflict hf hab hp hq hk (by simpa [q] using hl)
  have he : x = u := by simpa [q, hxa, hxb] using hxq
  exact hu (he ▸ hs x hxp)

omit [Fintype V] [DecidableRel G.Adj] in
/-- A walk in the colored part has endpoints of equal color exactly when its length is even. -/
theorem color_iff_even (c : V → Bool)
    (hc : ∀ x ∈ S, ∀ y ∈ S, G.Adj x y → c x ≠ c y)
    (p : G.Walk a b) (hs : ∀ z ∈ p.support, z ∈ S) :
    c a = c b ↔ p.length % 2 = 0 := by
  induction p with
  | nil => simp
  | @cons a x b h p ih =>
    have hs' : ∀ z ∈ p.support, z ∈ S := fun z hz => hs z (by simp [hz])
    have hne := hc a (hs a (by simp)) x (hs' x p.start_mem_support) h
    specialize ih hs'
    rw [SimpleGraph.Walk.length_cons]
    cases ha : c a <;> cases hx : c x <;> cases hb : c b <;>
      simp [ha,hx,hb] at ih hne ⊢ <;> omega

omit [Fintype V] [DecidableRel G.Adj] in
theorem Link.same_color (h : Link G S a b) (c : V → Bool)
    (hc : ∀ x ∈ S, ∀ y ∈ S, G.Adj x y → c x ≠ c y) : c a = c b := by
  obtain ⟨k,p,hk,_,hl,hs⟩ := h
  apply (color_iff_even c hc p hs).mpr
  cases k with
  | zero => omega
  | succ j =>
    rw [pow_succ] at hl
    omega

end BoundaryPath

open BoundaryPath

omit [DecidableRel G.Adj] in
/-- Suppose only a and b can have fewer than three neighbors inside S,
and both have at least two. Unless there is already a path of the desired
length between them, every third vertex of S is linked to a or b. -/
theorem CounterexampleOrderMinimal.two_terminal_paths
    (hmin : CounterexampleOrderMinimal G) (hf : ¬ HasDyadicCycle G)
    (hout : 2 ≤ Sᶜ.ncard) {a b : V} (ha : a ∈ S) (hb : b ∈ S) (hab : a ≠ b)
    (h2 : ∀ x ∈ S, 2 ≤ (S ∩ G.neighborSet x).ncard)
    (h3 : ∀ x ∈ S, x ≠ a → x ≠ b → 3 ≤ (S ∩ G.neighborSet x).ncard)
    (hgap : ¬ Link G S a b) {z : V} (hz : z ∈ S) (hza : z ≠ a) (hzb : z ≠ b) :
    Link G S z a ∨ Link G S z b := by
  let A : Set V := {z,a,b}
  have hsub : A ⊆ S := by
    intro x hx
    simp only [A, Set.mem_insert_iff, Set.mem_singleton_iff] at hx
    rcases hx with rfl | rfl | rfl <;> assumption
  have hc : A.ncard = 3 :=
    Set.ncard_eq_three.mpr ⟨z,a,b,hza,hzb,hab,rfl⟩
  have hoff (x : V) (hx : x ∈ S) (hn : x ∉ A) : 3 ≤ (S ∩ G.neighborSet x).ncard := by
    apply h3 x hx
    · rintro rfl; exact hn (by simp [A])
    · rintro rfl; exact hn (by simp [A])
  obtain ⟨k,x,y,p,hk,hxy,hx,hy,hp,hl,hs⟩ :=
    hmin.prescribed_boundary_path hf S A hout hsub hc.ge (fun x h => h2 x (hsub h)) hoff
  have h : Link G S x y := ⟨k,p,hk,hp,hl,hs⟩
  simp only [A, Set.mem_insert_iff, Set.mem_singleton_iff] at hx hy
  rcases hx with rfl | rfl | rfl <;> rcases hy with he | he | he <;> rw [he] at h hxy
  · exact (hxy rfl).elim
  · exact Or.inl h
  · exact Or.inr h
  · exact Or.inl h.symm
  · exact (hxy rfl).elim
  · exact (hgap h).elim
  · exact Or.inr h.symm
  · exact (hgap h.symm).elim
  · exact (hxy rfl).elim

omit [DecidableRel G.Adj] in
/-- In a bipartite piece, two possible degree-two vertices in the same part
must themselves be linked. The ambient graph need not be bipartite. -/
theorem CounterexampleOrderMinimal.bipartite_terminal_path
    (hmin : CounterexampleOrderMinimal G) (hf : ¬ HasDyadicCycle G)
    (hout : 2 ≤ Sᶜ.ncard) {a b : V} (ha : a ∈ S) (hb : b ∈ S) (hab : a ≠ b)
    (h2 : ∀ x ∈ S, 2 ≤ (S ∩ G.neighborSet x).ncard)
    (h3 : ∀ x ∈ S, x ≠ a → x ≠ b → 3 ≤ (S ∩ G.neighborSet x).ncard)
    (c : V → Bool) (hc : ∀ x ∈ S, ∀ y ∈ S, G.Adj x y → c x ≠ c y)
    (heq : c a = c b) : Link G S a b := by
  by_contra hgap
  have hc2 := h2 a ha
  obtain ⟨z,hz,haz⟩ := (Set.ncard_pos (Set.toFinite _)).mp
    (show 0 < (S ∩ G.neighborSet a).ncard by omega)
  have hne := hc a ha z hz haz
  have hza : z ≠ a := fun h => hne (congrArg c h.symm)
  have hzb : z ≠ b := fun h => hne (heq.trans (congrArg c h.symm))
  rcases hmin.two_terminal_paths hf hout ha hb hab h2 h3 hgap hz hza hzb with h | h
  · exact hne (h.same_color c hc).symm
  · exact hne (heq.trans (h.same_color c hc).symm)

omit [DecidableRel G.Adj] in
/-- The two possible degree-two vertices of a bipartite piece cannot
belong to the same part and have a common exterior neighbor. -/
theorem CounterexampleOrderMinimal.no_bipartite_terminal_fork
    (hmin : CounterexampleOrderMinimal G) (hf : ¬ HasDyadicCycle G)
    (hout : 2 ≤ Sᶜ.ncard) {a b : V} (ha : a ∈ S) (hb : b ∈ S) (hab : a ≠ b)
    (h2 : ∀ x ∈ S, 2 ≤ (S ∩ G.neighborSet x).ncard)
    (h3 : ∀ x ∈ S, x ≠ a → x ≠ b → 3 ≤ (S ∩ G.neighborSet x).ncard)
    (c : V → Bool) (hc : ∀ x ∈ S, ∀ y ∈ S, G.Adj x y → c x ≠ c y)
    (heq : c a = c b) (hu : u ∉ S) (hau : G.Adj a u) (hbu : G.Adj b u) : False :=
  not_link_of_common_exterior hf hab hu hau hbu
    (hmin.bipartite_terminal_path hf hout ha hb hab h2 h3 c hc heq)

end Erdos64
