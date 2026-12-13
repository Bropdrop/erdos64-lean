module

public import Mathlib.Combinatorics.SimpleGraph.Acyclic

/-!
# Consistent parities of returns through one exterior component

Choose an attachment once per index, and take all routes in the same
spanning tree of the exterior set. Different indices can choose the
same neighbor. In this case the interior path has length zero.
-/

@[expose] public section
namespace Erdos64
open SimpleGraph

private theorem tree_walk_parity {V : Type} {T : SimpleGraph V} (tree : T.IsTree)
    (root : V) {u v : V} (p : T.Walk u v) :
    p.length % 2 = (T.dist root u + T.dist root v) % 2 := by
  induction p with
  | nil => rw [Walk.length_nil]; omega
  | cons h p ih =>
    rw [Walk.length_cons]
    have := tree.dist_eq_dist_add_one_of_adj root h
    omega

/-- One function fixes the length parity for all pairs of distinct
contacts. The simple paths include both attachment edges and have
all their internal vertices in the connected exterior set. -/
theorem contact_tree {V : Type} (G : SimpleGraph V) {a : V}
    (A : G.Walk a a) (S : Set V) (conn : (G.induce S).Connected)
    (avoid : ∀ z ∈ A.support, z ∉ S) :
    ∃ f : ℕ → ℕ, ∀ i j : ℕ, A.getVert i ≠ A.getVert j →
      (∃ z ∈ S, G.Adj (A.getVert i) z) → (∃ z ∈ S, G.Adj (A.getVert j) z) →
      ∃ p : G.Walk (A.getVert i) (A.getVert j), p.IsPath ∧ 2 ≤ p.length ∧
        p.length % 2 = (f i + f j) % 2 ∧
        ∀ z ∈ p.support, z = A.getVert i ∨ z = A.getVert j ∨ z ∈ S := by
  classical
  obtain ⟨T, le, tree⟩ := conn.exists_isTree_le
  let root : S := conn.nonempty.some
  have neighbors (i : ℕ) : ∃ x : S,
      (∃ z ∈ S, G.Adj (A.getVert i) z) → G.Adj (A.getVert i) x.val := by
    by_cases h : ∃ z ∈ S, G.Adj (A.getVert i) z
    · obtain ⟨z, hz, adj⟩ := h
      exact ⟨⟨z, hz⟩, fun _ => adj⟩
    · exact ⟨root, fun e => (h e).elim⟩
  choose next adj using neighbors
  refine ⟨fun i => T.dist root (next i), ?_⟩
  intro i j ne hi hj
  obtain ⟨p, hp, _⟩ := tree.existsUnique_path (next i) (next j)
  let F := (Embedding.induce (G := G) S).toHom.comp (Hom.ofLE le)
  have inj : Function.Injective F := Subtype.val_injective
  let q : G.Walk (next i).val (next j).val := p.map F
  have hq : q.IsPath := hp.map inj
  have inside (z) (hz : z ∈ q.support) : z ∈ S := by
    rw [show q.support = p.support.map F from Walk.support_map F p, List.mem_map] at hz
    obtain ⟨x, _, rfl⟩ := hz
    exact x.property
  have outside (k : ℕ) : A.getVert k ∉ q.support :=
    fun h => avoid _ (A.getVert_mem_support k) (inside _ h)
  refine ⟨(Walk.cons (adj i hi) q).concat (adj j hj).symm, ?_, ?_, ?_, ?_⟩
  · apply (hq.cons (outside i)).concat
    simp [ne.symm, outside]
  · rw [Walk.length_concat, Walk.length_cons]
    omega
  · rw [Walk.length_concat, Walk.length_cons, show q.length = p.length from Walk.length_map F p]
    exact (show (p.length + 1 + 1) % 2 = p.length % 2 by omega).trans (tree_walk_parity tree root p)
  · intro z hz
    rw [Walk.support_concat, List.mem_append, List.mem_singleton, Walk.support_cons,
      List.mem_cons] at hz
    rcases hz with (rfl | h) | rfl
    · exact .inl rfl
    · exact .inr (.inr (inside _ h))
    · exact .inr (.inl rfl)

end Erdos64
