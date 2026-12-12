module

public import Minimality

/-!
# Opening a simple cycle across a two-edge cut
-/

@[expose] public section

namespace Erdos64

/-- Two independent edges are precisely the edges crossing a cut. -/
structure TwoCut {V : Type} (G : SimpleGraph V) (b : V → Bool) (a₀ a₁ c₀ c₁ : V) : Prop where
  left : a₀ ≠ a₁
  right : c₀ ≠ c₁
  a0 : b a₀ = false
  a1 : b a₁ = false
  c0 : b c₀ = true
  c1 : b c₁ = true
  edge0 : G.Adj a₀ c₀
  edge1 : G.Adj a₁ c₁
  only : ∀ x y, G.Adj x y → b x = false → b y = true →
    (x = a₀ ∧ y = c₀) ∨ (x = a₁ ∧ y = c₁)

namespace TwoCut

open SimpleGraph

variable {V : Type} {G : SimpleGraph V} {b : V → Bool} {a₀ a₁ c₀ c₁ : V}

/-- A crossing edge is one of the two listed edges, in either orientation. -/
theorem crossing_edge (T : TwoCut G b a₀ a₁ c₀ c₁) {x y : V} (h : G.Adj x y)
    (hne : b x ≠ b y) : s(x,y) = s(a₀,c₀) ∨ s(x,y) = s(a₁,c₁) := by
  cases hx : b x <;> cases hy : b y
  · exact (hne (hx.trans hy.symm)).elim
  · rcases T.only _ _ h hx hy with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
    · exact .inl rfl
    · exact .inr rfl
  · rw [Sym2.eq_swap]
    rcases T.only _ _ h.symm hy hx with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
    · exact .inl rfl
    · exact .inr rfl
  · exact (hne (hx.trans hy.symm)).elim

/-- Any walk avoiding both crossing edges stays on the starting side. -/
theorem side (T : TwoCut G b a₀ a₁ c₀ c₁) {u v : V} (p : G.Walk u v)
    (h₀ : s(a₀,c₀) ∉ p.edges) (h₁ : s(a₁,c₁) ∉ p.edges) :
    ∀ x ∈ p.support, b x = b u := by
  induction p with
  | nil => simp
  | @cons u w v h p ih =>
    rw [Walk.edges_cons, List.mem_cons, not_or] at h₀ h₁
    have he : b u = b w := by
      by_contra hne
      exact (T.crossing_edge h hne).elim (fun e => h₀.1 e.symm) (fun e => h₁.1 e.symm)
    intro x hx
    rw [Walk.support_cons, List.mem_cons] at hx
    rcases hx with rfl | hx
    · rfl
    · exact (ih h₀.2 h₁.2 x hx).trans he.symm

private theorem split_edge {u v a c : V} (p : G.Walk u v) (he : s(a,c) ∈ p.edges) :
    ∃ (x y : V) (e : G.Adj x y) (q : G.Walk u x) (r : G.Walk y v),
      s(a,c) = s(x,y) ∧ p = q.append (.cons e r) := by
  induction p with
  | nil => simp at he
  | @cons u w v h p ih =>
    rw [Walk.edges_cons, List.mem_cons] at he
    rcases he with he | he
    · exact ⟨u,w,h,.nil,p,he,rfl⟩
    obtain ⟨x,y,e,q,r,hxy,rfl⟩ := ih he
    exact ⟨x,y,e,.cons h q,r,hxy,rfl⟩

/-- Start a cycle at the indicated split. -/
private theorem swap_append {u v : V} {p : G.Walk u v} {q : G.Walk v u}
    (h : (p.append q).IsCycle) : (q.append p).IsCycle := by
  rw [Walk.isCycle_def, Walk.isTrail_def, Walk.edges_append, Walk.tail_support_append,
    ne_eq, Walk.eq_nil_iff_nil, Walk.nil_append_iff] at h ⊢
  exact ⟨List.nodup_append_comm.mp h.1, fun hn => h.2.1 hn.symm,
    List.nodup_append_comm.mp h.2.2⟩

/-- Delete a specified cycle edge and orient the remaining simple path. -/
private theorem open_edge {v a c : V} {p : G.Walk v v} (hp : p.IsCycle)
    (he : s(a,c) ∈ p.edges) :
    ∃ q : G.Walk a c, q.IsPath ∧ s(a,c) ∉ q.edges ∧ p.length = q.length + 1 := by
  obtain ⟨x,y,e,q,r,hxy,rfl⟩ := split_edge p he
  have h := swap_append hp
  rw [Walk.cons_append, Walk.cons_isCycle_iff] at h
  rcases Sym2.eq_iff.mp hxy with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
  · exact ⟨(r.append q).reverse,h.1.reverse,by simpa only [Walk.edges_reverse,List.mem_reverse] using h.2, by simp; omega⟩
  · exact ⟨r.append q,h.1,by rw [Sym2.eq_swap]; exact h.2,by simp; omega⟩

private theorem split_sides {u v : V} (p : G.Walk u v)
    (hu : b u = false) (hv : b v = true) :
    ∃ (x y : V) (e : G.Adj x y) (q : G.Walk u x) (r : G.Walk y v),
      b x = false ∧ b y = true ∧ p = q.append (.cons e r) := by
  induction p with
  | nil => simp [hu] at hv
  | @cons u w v h p ih =>
    cases hw : b w
    · obtain ⟨x,y,e,q,r,hx,hy,rfl⟩ := ih hw hv
      exact ⟨x,y,e,.cons h q,r,hx,hy,rfl⟩
    · exact ⟨u,w,h,.nil,p,hu,hw,rfl⟩

private theorem extract₀ (T : TwoCut G b a₀ a₁ c₀ c₁) {v : V} {p : G.Walk v v}
    (hp : p.IsCycle) (he : s(a₀,c₀) ∈ p.edges) :
    ∃ (q : G.Walk a₀ a₁) (r : G.Walk c₀ c₁), q.IsPath ∧ r.IsPath ∧
      (∀ x ∈ q.support, b x = false) ∧ (∀ y ∈ r.support, b y = true) ∧
      p.length = q.length + r.length + 2 := by
  obtain ⟨w,hw,h₀,hl⟩ := open_edge hp he
  obtain ⟨x,y,e,q,r,hx,hy,rfl⟩ := split_sides w T.a0 T.c0
  rw [Walk.edges_append,Walk.edges_cons,List.mem_append,List.mem_cons,not_or,not_or] at h₀
  rcases T.only _ _ e hx hy with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
  · exact (h₀.2.1 rfl).elim
  have ht := hw.isTrail.edges_nodup
  rw [Walk.edges_append,Walk.edges_cons,List.nodup_append',List.nodup_cons] at ht
  have hq := T.side q h₀.1 (fun h => ht.2.2 h List.mem_cons_self)
  have hr := T.side r h₀.2.2 ht.2.1.1
  refine ⟨q,r.reverse,hw.of_append_left,hw.of_append_right.of_cons.reverse,?_,?_,?_⟩
  · exact fun z hz => (hq z hz).trans T.a0
  · simpa [T.c1] using hr
  · rw [Walk.length_append,Walk.length_cons] at hl
    rw [Walk.length_reverse]
    omega

/-- Every simple cycle that crosses the cut splits into one simple path
on each side and the two crossing edges. -/
theorem extract (T : TwoCut G b a₀ a₁ c₀ c₁) {v : V} {p : G.Walk v v}
    (hp : p.IsCycle) (he : ∃ x y, s(x,y) ∈ p.edges ∧ b x ≠ b y) :
    ∃ (q : G.Walk a₀ a₁) (r : G.Walk c₀ c₁), q.IsPath ∧ r.IsPath ∧
      (∀ x ∈ q.support, b x = false) ∧ (∀ y ∈ r.support, b y = true) ∧
      p.length = q.length + r.length + 2 := by
  obtain ⟨x,y,hxy,hne⟩ := he
  rcases T.crossing_edge (p.adj_of_mem_edges hxy) hne with h | h
  · exact T.extract₀ hp (h ▸ hxy)
  let U : TwoCut G b a₁ a₀ c₁ c₀ :=
    ⟨T.left.symm,T.right.symm,T.a1,T.a0,T.c1,T.c0,T.edge1,T.edge0,
      fun u w e hu hw => (T.only u w e hu hw).symm⟩
  obtain ⟨q,r,hq,hr,hs,ht,hl⟩ := U.extract₀ hp (h ▸ hxy)
  exact ⟨q.reverse,r.reverse,hq.reverse,hr.reverse,by simpa using hs,by simpa using ht,
    by simpa using hl⟩

end TwoCut
end Erdos64
