module

public import Mathlib.Combinatorics.SimpleGraph.Metric
public import Erdos64.PathIntersection

/-!
# Exact lengths from a complete bipartite minor

Route costs include every edge of a visit to a branch set. Different
columns may use the very same attachment in a row. The path inside
that row can then have length zero. No upper bound or congruence is
assumed on any of the lengths.
-/

@[expose] public section
namespace Erdos64
open SimpleGraph

variable {V I J : Type*} {G : SimpleGraph V}

/-- Vertex sets of a complete bipartite minor, its chosen attachment
vertices, paths inside rows, and routes between rows through columns.
The two edges incident with a column count in its route length. -/
def minorRoutes (G : SimpleGraph V) (R : I → Set V) (C : J → Set V)
    (a : I → J → V) (r : ∀ i x y, G.Walk (a i x) (a i y))
    (q : ∀ x i j, G.Walk (a i x) (a j x)) : Prop :=
  (∀ {i j}, i ≠ j → ∀ {v}, v ∈ R i → v ∈ R j → False) ∧
  (∀ {x y}, x ≠ y → ∀ {v}, v ∈ C x → v ∈ C y → False) ∧
  (∀ {i x v}, v ∈ R i → v ∈ C x → False) ∧
  (∀ i x, a i x ∈ R i) ∧
  (∀ i x y, (r i x y).IsPath ∧ ∀ v ∈ (r i x y).support, v ∈ R i) ∧
  (∀ x {i j}, i ≠ j → (q x i j).IsPath ∧ 2 ≤ (q x i j).length ∧
    ∀ v ∈ (q x i j).support, v ≠ a i x → v ≠ a j x → v ∈ C x)

variable {R : I → Set V} {C : J → Set V} {a : I → J → V}
    {r : ∀ i x y, G.Walk (a i x) (a i y)} {q : ∀ x i j, G.Walk (a i x) (a j x)}
    {i j k : I} {x y z : J}

private theorem join_paths {u v w : V} {p : G.Walk u v} {s : G.Walk v w}
    (hp : p.IsPath) (hs : s.IsPath)
    (meet : ∀ b ∈ p.support, b ∈ s.support → b = v) :
    (p.append s).IsPath := by
  refine (Walk.isPath_append _ _).mpr ⟨hp, hs.tail, ?_⟩
  intro b bp bs
  have e := meet b bp (List.mem_of_mem_tail bs)
  have h := hs.support_nodup
  rw [← s.cons_tail_support, List.nodup_cons] at h
  exact h.1 (e ▸ bs)

/-- Close one column route by any return with interior outside both
endpoint rows and that column. Use the two actual row paths. -/
private theorem close_route (model : minorRoutes G R C a r q) (ij : i ≠ j)
    (p : G.Walk (a i y) (a j z)) (hp : p.IsPath) (long : 2 ≤ p.length)
    (off : ∀ v ∈ p.support, v ≠ a i y → v ≠ a j z →
      v ∉ R i ∧ v ∉ R j ∧ v ∉ C x) :
    ((q x i j).append (((r i x y).append p).append (r j z x)).reverse).IsCycle := by
  obtain ⟨rows, _, cross, port, row, col⟩ := model
  obtain ⟨hs, ins⟩ := row i x y
  obtain ⟨ht, int⟩ := row j z x
  obtain ⟨hq, lq, through⟩ := col x ij
  have hsp := join_paths hs hp (by
    intro v vs vp
    by_contra vi
    have vr := ins v vs
    have vj : v ≠ a j z := fun e => rows ij vr (e.symm ▸ port j z)
    exact (off v vp vi vj).1 vr)
  have rest := join_paths hsp ht (by
    intro v h vt
    have vr := int v vt
    rcases (Walk.mem_support_append_iff _ _).mp h with vs | vp
    · exact (rows ij (ins v vs) vr).elim
    by_contra vj
    have vi : v ≠ a i y := fun e => rows ij (e.symm ▸ port i y) vr
    exact (off v vp vi vj).2.1 vr)
  refine isCycle_of_disjoint_paths hq rest ?_ ?_
  · simp only [Walk.length_append]
    omega
  rintro ⟨v, vi, vj, vq, h⟩
  have vc := through v vq vi vj
  simp only [Walk.mem_support_append_iff] at h
  rcases h with (vs | vp) | vt
  · exact cross (ins v vs) vc
  · have left : v ≠ a i y := fun e => cross (port i y) (e ▸ vc)
    have right : v ≠ a j z := fun e => cross (port j z) (e ▸ vc)
    exact (off v vp left right).2.2 vc
  · exact cross (int v vt) vc

/-- Realize the two-row, two-column length with no prescribed
ordering of attachments in either row. -/
theorem minor_two (model : minorRoutes G R C a r q) (ij : i ≠ j) (xy : x ≠ y) :
    ∃ w : G.Walk (a i x) (a i x), w.IsCycle ∧
      w.length = (q x i j).length + (r i x y).length + (q y i j).length +
        (r j y x).length ∧
      ∀ v, v ∈ w.support ↔ v ∈ (q x i j).support ∨ v ∈ (r i x y).support ∨
        v ∈ (q y i j).support ∨ v ∈ (r j y x).support := by
  obtain ⟨hq, len, inside⟩ := model.2.2.2.2.2 y ij
  have cycle := close_route (x := x) model ij (q y i j) hq len (by
    intro v vp vi vj
    have vy := inside v vp vi vj
    exact ⟨fun h => model.2.2.1 h vy, fun h => model.2.2.1 h vy, fun h => model.2.1 xy h vy⟩)
  refine ⟨_, cycle, ?_, ?_⟩
  · simp only [Walk.length_append, Walk.length_reverse, Nat.add_assoc]
  · intro v
    simp only [Walk.mem_support_append_iff, Walk.support_reverse, List.mem_reverse, or_assoc]

/-- The other path from row i to row j uses the third row k.
All six chosen path lengths contribute, even when a row visit
has length zero. -/
theorem minor_three (model : minorRoutes G R C a r q)
    (ij : i ≠ j) (ik : i ≠ k) (jk : j ≠ k)
    (xy : x ≠ y) (xz : x ≠ z) (yz : y ≠ z) :
    ∃ w : G.Walk (a i x) (a i x), w.IsCycle ∧
      w.length = (q x i j).length + (r i x y).length + (q y i k).length +
        (r k y z).length + (q z k j).length + (r j z x).length ∧
      ∀ v, v ∈ w.support ↔ v ∈ (q x i j).support ∨ v ∈ (r i x y).support ∨
        v ∈ (q y i k).support ∨ v ∈ (r k y z).support ∨
        v ∈ (q z k j).support ∨ v ∈ (r j z x).support := by
  obtain ⟨rows, cols, cross, port, row, col⟩ := model
  obtain ⟨hy, ly, iy⟩ := col y ik
  obtain ⟨hz, _, iz⟩ := col z jk.symm
  obtain ⟨hk, onk⟩ := row k y z
  have left := join_paths hy hk (by
    intro v vy vk
    by_contra ne
    have vr := onk v vk
    have vi : v ≠ a i y := fun e => rows ik (e.symm ▸ port i y) vr
    exact cross vr (iy v vy vi ne))
  have via := join_paths left hz (by
    intro v h vz
    by_contra ne
    have side : v ∈ R i ∨ v ∈ R k ∨ v ∈ C y := by
      rcases (Walk.mem_support_append_iff _ _).mp h with vy | vk
      · by_cases vi : v = a i y
        · exact .inl (vi.symm ▸ port i y)
        by_cases vk : v = a k y
        · exact .inr (.inl (vk.symm ▸ port k y))
        exact .inr (.inr (iy v vy vi vk))
      · exact .inr (.inl (onk v vk))
    have vj : v ≠ a j z := by
      intro e
      have h' : v ∈ R j := e.symm ▸ port j z
      rcases side with vi | vk | vy
      · exact rows ij vi h'
      · exact rows jk h' vk
      · exact cross h' vy
    have vc := iz v vz ne vj
    rcases side with vi | vk | vy
    · exact cross vi vc
    · exact cross vk vc
    · exact cols yz vy vc)
  have cycle := close_route (x := x) ⟨rows, cols, cross, port, row, col⟩ ij
    (((q y i k).append (r k y z)).append (q z k j)) via
    (by simp only [Walk.length_append]; omega) (by
      intro v h vi vj
      have middle (vk : v ∈ R k) : v ∉ R i ∧ v ∉ R j ∧ v ∉ C x :=
        ⟨fun u => rows ik u vk, fun u => rows jk u vk, cross vk⟩
      simp only [Walk.mem_support_append_iff] at h
      rcases h with (vy | vk) | vz
      · by_cases vk : v = a k y
        · exact middle (vk.symm ▸ port k y)
        have vc := iy v vy vi vk
        exact ⟨fun u => cross u vc, fun u => cross u vc, fun u => cols xy u vc⟩
      · exact middle (onk v vk)
      · by_cases vk : v = a k z
        · exact middle (vk.symm ▸ port k z)
        have vc := iz v vz vk vj
        exact ⟨fun u => cross u vc, fun u => cross u vc, fun u => cols xz u vc⟩)
  refine ⟨_, cycle, ?_, ?_⟩
  · simp only [Walk.length_append, Walk.length_reverse, Nat.add_assoc]
  · intro v
    simp only [Walk.mem_support_append_iff, Walk.support_reverse, List.mem_reverse, or_assoc]

/-- An exact power in a two-column sum forces a dyadic cycle.
The two column lengths already force exponent at least two. -/
theorem minor_two_dyadic (model : minorRoutes G R C a r q) (ij : i ≠ j) (xy : x ≠ y)
    (e : ℕ) (cost : (q x i j).length + (r i x y).length + (q y i j).length +
      (r j y x).length = 2 ^ e) : HasDyadicCycle G := by
  obtain ⟨w, cycle, len, _⟩ := minor_two model ij xy
  have hx := (model.2.2.2.2.2 x ij).2.1
  have hy := (model.2.2.2.2.2 y ij).2.1
  refine ⟨e, _, w, ?_, cycle, len.trans cost⟩
  by_contra! ne
  rcases (show e = 0 ∨ e = 1 by omega) with rfl | rfl <;> simp only [pow_zero, pow_one] at cost <;>
    omega

/-- An exact power in a three-column sum forces a dyadic cycle. -/
theorem minor_three_dyadic (model : minorRoutes G R C a r q)
    (ij : i ≠ j) (ik : i ≠ k) (jk : j ≠ k)
    (xy : x ≠ y) (xz : x ≠ z) (yz : y ≠ z)
    (e : ℕ) (cost : (q x i j).length + (r i x y).length + (q y i k).length +
      (r k y z).length + (q z k j).length + (r j z x).length = 2 ^ e) :
    HasDyadicCycle G := by
  obtain ⟨w, cycle, len, _⟩ := minor_three model ij ik jk xy xz yz
  have hx := (model.2.2.2.2.2 x ij).2.1
  have hy := (model.2.2.2.2.2 y ik).2.1
  refine ⟨e, _, w, ?_, cycle, len.trans cost⟩
  by_contra! ne
  rcases (show e = 0 ∨ e = 1 by omega) with rfl | rfl <;> simp only [pow_zero, pow_one] at cost <;>
    omega


private theorem in_branch {S : Set V} {H : SimpleGraph S} (sub : H ≤ G.induce S)
    (conn : H.Connected) (u v : S) :
    ∃ p : G.Walk u.val v.val, p.IsPath ∧ (∀ b ∈ p.support, b ∈ S) ∧
      p.length = H.dist u v := by
  obtain ⟨p, hp, len⟩ := conn.exists_path_of_dist u v
  let f := (Embedding.induce (G := G) S).toHom.comp (Hom.ofLE sub)
  have injective : Function.Injective f := Subtype.val_injective
  refine ⟨p.map f, hp.map injective, ?_, (Walk.length_map f p).trans len⟩
  intro b hb
  change b ∈ (p.map f).support at hb
  rw [Walk.support_map, List.mem_map] at hb
  obtain ⟨w, _, rfl⟩ := hb
  exact w.property

/-- A complete bipartite minor supplies a simultaneous system of
routes. Take the connected graph on each branch set to be its
induced graph, or any chosen spanning tree. The distances are
measured in these graphs, never in a contracted minor. -/
theorem minor_routes (G : SimpleGraph V) (R : I → Set V) (C : J → Set V)
    (rows : ∀ {i j}, i ≠ j → ∀ {v}, v ∈ R i → v ∈ R j → False)
    (cols : ∀ {x y}, x ≠ y → ∀ {v}, v ∈ C x → v ∈ C y → False)
    (cross : ∀ {i x v}, v ∈ R i → v ∈ C x → False)
    (H : ∀ i, SimpleGraph (R i)) (K : ∀ x, SimpleGraph (C x))
    (hR : ∀ i, H i ≤ G.induce (R i)) (hC : ∀ x, K x ≤ G.induce (C x))
    (connR : ∀ i, (H i).Connected) (connC : ∀ x, (K x).Connected)
    (links : ∀ i x, ∃ u : R i, ∃ v : C x, G.Adj u.val v.val) :
    ∃ (u : ∀ i, J → R i) (v : ∀ x, I → C x)
      (p : ∀ i x y, G.Walk (u i x).val (u i y).val)
      (s : ∀ x i j, G.Walk (u i x).val (u j x).val),
      minorRoutes G R C (fun i x => (u i x).val) p s ∧
      (∀ i x, G.Adj (u i x).val (v x i).val) ∧
      (∀ i x y, (p i x y).length = (H i).dist (u i x) (u i y)) ∧
      ∀ x i j, (s x i j).length = (K x).dist (v x i) (v x j) + 2 := by
  choose u v adj using links
  choose p hp inp lp using fun i x y =>
    in_branch (hR i) (connR i) (u i x) (u i y)
  choose t ht int lt using fun x i j =>
    in_branch (hC x) (connC x) (v i x) (v j x)
  let s := fun x i j => (Walk.cons (adj i x) (t x i j)).concat (adj j x).symm
  have length (x i j) : (s x i j).length = (K x).dist (v i x) (v j x) + 2 := by
    unfold s
    rw [Walk.length_concat, Walk.length_cons, lt]
  refine ⟨u, fun x i => v i x, p, s, ?_, adj, lp, length⟩
  refine ⟨rows, cols, cross, fun i x => (u i x).property,
    fun i x y => ⟨hp i x y, inp i x y⟩, ?_⟩
  intro x i j ij
  refine ⟨?_, by rw [length]; omega, ?_⟩
  · have outside (k) : (u k x).val ∉ (t x i j).support :=
      fun h => cross (u k x).property (int x i j _ h)
    apply ((ht x i j).cons (outside i)).concat
    rw [Walk.support_cons, List.mem_cons]
    rintro (e | h)
    · exact rows ij (u i x).property (e ▸ (u j x).property)
    · exact outside j h
  · intro b hb bi bj
    unfold s at hb
    rw [Walk.support_concat, List.mem_append, List.mem_singleton, Walk.support_cons,
      List.mem_cons] at hb
    exact int x i j b ((hb.resolve_right bj).resolve_left bi)

end Erdos64
