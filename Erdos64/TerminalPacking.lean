module

public import Mathlib.Combinatorics.SimpleGraph.Matching
public import Mathlib.Combinatorics.SimpleGraph.DegreeSum
public import K4Cover

/-!
# Packing the support of an even subgraph

An even edge set in a subcubic graph can have many components. Count
only components carrying edges, and open each cycle once. A bound
on coverage by disjoint paths now gives a strict component bound
for any heavier even edge set. The ambient graph can have arbitrary
degrees, as only the selected edges must be subcubic.
-/

@[expose] public section
namespace Erdos64
open SimpleGraph

variable {V : Type*} {G H : SimpleGraph V}

/-- Components that contain an endpoint of a selected edge. -/
def activeComponents (H : SimpleGraph V) : Set H.ConnectedComponent :=
  H.connectedComponentMk '' H.support

/-- Any family of at most `k` vertex-disjoint simple paths in `G`
covers at most `b` vertices. A path may consist of a single vertex. -/
def pathCapacity (G : SimpleGraph V) (k b : ℕ) : Prop :=
  ∀ n ≤ k, ∀ (x y : Fin n → V) (p : ∀ i, G.Walk (x i) (y i)),
    (∀ i, (p i).IsPath) →
    (∀ i j, i ≠ j → List.Disjoint (p i).support (p j).support) →
    {v | ∃ i, v ∈ (p i).support}.ncard ≤ b

variable [Finite V]

private theorem cycle_union (sub : ∀ v, (H.neighborSet v).ncard ≤ 3)
    (even : ∀ v, Even (H.neighborSet v).ncard) : H.IsCycles := by
  intro v hv
  have := (Set.ncard_pos (Set.toFinite _)).mpr hv
  obtain ⟨k, hk⟩ := even v
  have := sub v
  omega

private theorem support_weight (cy : H.IsCycles) :
    H.support.ncard = H.edgeSet.ncard := by
  classical
  let := Fintype.ofFinite V
  have degree (v : V) : H.degree v = if v ∈ H.support then 2 else 0 := by
    by_cases hv : v ∈ H.support
    · rw [ite_eq_left hv, ← H.card_neighborSet_eq_degree, ← Nat.card_eq_fintype_card,
        Nat.card_coe_set_eq]
      exact cy ((H.mem_support).mp hv)
    · rw [ite_eq_right hv]
      exact Nat.eq_zero_of_not_pos (fun h => hv ((H.degree_pos_iff_mem_support v).mp h))
  have hs : (Finset.univ.filter (fun v => v ∈ H.support) : Finset V).card =
      H.support.ncard := by
    rw [← Set.ncard_coe_finset]
    congr 1
    ext v
    simp
  have h := H.sum_degrees_eq_twice_card_edges
  simp_rw [degree] at h
  rw [← Finset.sum_filter, Finset.sum_const, smul_eq_mul, hs,
    ← Set.ncard_coe_finset H.edgeFinset, H.coe_edgeFinset] at h
  omega

omit [Finite V] in
private theorem active_support {c : H.ConnectedComponent} (hc : c ∈ activeComponents H) :
    c.supp ⊆ H.support := by
  obtain ⟨x, hx, e⟩ := hc
  intro y hy
  by_cases h : y = x
  · exact h.symm ▸ hx
  exact mem_support_of_reachable h (c.reachable_of_mem_supp hy ((c.mem_supp_iff x).mpr e))

/-- One component gives one actual cycle on precisely its vertices,
of length the number of those vertices, using only selected edges. -/
theorem terminal_component_cycle (incl : H ≤ G) (sub : ∀ v, (H.neighborSet v).ncard ≤ 3)
    (even : ∀ v, Even (H.neighborSet v).ncard)
    {c : H.ConnectedComponent} (hc : c ∈ activeComponents H) :
    ∃ (x : V) (w : G.Walk x x), w.IsCycle ∧ w.length = c.supp.ncard ∧
      (∀ v, v ∈ w.support ↔ v ∈ c.supp) ∧ ∀ e ∈ w.edges, e ∈ H.edgeSet := by
  classical
  obtain ⟨x, hx, e⟩ := hc
  obtain ⟨p, hp, verts⟩ := (cycle_union sub even).exists_cycle_toSubgraph_verts_eq_connectedComponentSupp
    ((c.mem_supp_iff x).mpr e) ((H.mem_support).mp hx)
  have exactSupp (v : V) : v ∈ p.support ↔ v ∈ c.supp := by
    rw [← verts, Walk.mem_verts_toSubgraph]
  have vertices : (↑p.support.tail.toFinset : Set V) = c.supp := by
    ext v
    rw [← exactSupp, Finset.mem_coe, List.mem_toFinset, p.mem_support_iff]
    exact ⟨Or.inr, fun h => h.elim (fun h' => h'.symm ▸ Walk.end_mem_tail_support hp.not_nil) id⟩
  refine ⟨x, p.mapLe incl, hp.mapLe incl, ?_, ?_, ?_⟩
  · rw [Walk.length_mapLe, ← vertices, Set.ncard_coe_finset,
      List.toFinset_card_of_nodup hp.support_nodup, List.length_tail, Walk.length_support]
    omega
  · rw [Walk.support_mapLe_eq_support]
    exact exactSupp
  · rw [Walk.edges_mapLe_eq_edges]
    exact fun _ he => p.edges_subset_edgeSet he

/-- A dyadic *component* order suffices even if the entire selection
is disconnected. No premise about the number of other components is needed. -/
theorem terminal_component_dyadic (incl : H ≤ G) (sub : ∀ v, (H.neighborSet v).ncard ≤ 3)
    (even : ∀ v, Even (H.neighborSet v).ncard)
    (c : H.ConnectedComponent) (k : ℕ) (hk : 2 ≤ k) (size : c.supp.ncard = 2 ^ k) :
    HasDyadicCycle G := by
  have many : 1 < c.supp.ncard := by
    rw [size]
    exact lt_of_lt_of_le (show 1 < 2^2 by decide) (Nat.pow_le_pow_right (by decide) hk)
  have hc : c ∈ activeComponents H := by
    by_contra empty
    apply many.not_ge
    apply (Set.ncard_le_one (Set.toFinite _)).mpr
    intro x hx y hy
    by_contra ne
    exact empty ⟨x, mem_support_of_reachable ne (c.reachable_of_mem_supp hx hy),
      (c.mem_supp_iff x).mp hx⟩
  obtain ⟨x, w, hw, len, _⟩ := terminal_component_cycle incl sub even hc
  exact ⟨k, x, w, hk, hw, len.trans size⟩

/-- Enumerate the components carrying edges, open each simple cycle
once and keep the original graph and vertices. The union of these
disjoint paths has cardinality exactly the number of selected edges. -/
theorem terminal_path_packing (incl : H ≤ G) (sub : ∀ v, (H.neighborSet v).ncard ≤ 3)
    (even : ∀ v, Even (H.neighborSet v).ncard) :
    ∃ (x y : Fin (activeComponents H).ncard → V) (p : ∀ i, G.Walk (x i) (y i)),
      (∀ i, (p i).IsPath) ∧
      (∀ i j, i ≠ j → List.Disjoint (p i).support (p j).support) ∧
      (∀ i, ∀ e ∈ (p i).edges, e ∈ H.edgeSet) ∧
      {v | ∃ i, v ∈ (p i).support} = H.support ∧
      {v | ∃ i, v ∈ (p i).support}.ncard = H.edgeSet.ncard := by
  let f : Fin (activeComponents H).ncard ≃ activeComponents H :=
    (Finite.equivFin (activeComponents H)).symm
  choose x w hw len verts edges using fun i =>
    terminal_component_cycle incl sub even (f i).property
  have exactSupp (i) (v : V) : v ∈ (w i).tail.support ↔ v ∈ (f i).val.supp := by
    rw [← verts i, ← Walk.cons_support_tail (hw i).not_nil, List.mem_cons]
    exact ⟨Or.inr, fun h => h.elim (fun h' => h'.symm ▸ (w i).tail.end_mem_support) id⟩
  have cover : {v | ∃ i, v ∈ (w i).tail.support} = H.support := by
    ext v
    constructor
    · rintro ⟨i, hv⟩
      exact active_support (f i).property ((exactSupp i v).mp hv)
    · intro hv
      let c : activeComponents H := ⟨H.connectedComponentMk v, v, hv, rfl⟩
      refine ⟨f.symm c, (exactSupp _ _).mpr ?_⟩
      rw [f.apply_symm_apply]
      exact (c.val.mem_supp_iff v).mpr rfl
  refine ⟨fun i => (w i).snd, x, fun i => (w i).tail, fun i => (hw i).isPath_tail,
    ?_, ?_, cover, ?_⟩
  · intro i j ne v hi hj
    exact ne (f.injective (Subtype.ext (ConnectedComponent.eq_of_common_vertex
      ((exactSupp i v).mp hi) ((exactSupp j v).mp hj))))
  · intro i e he
    rw [Walk.edges_tail] at he
    exact edges i e (List.mem_of_mem_tail he)
  · rw [cover]
    exact support_weight (cycle_union sub even)

/-- Finite form of the obstruction to joining a large even set.
Any even subcubic selection heavier than a coverage bound for
`k` disjoint paths has strictly more than `k` nontrivial components. -/
theorem terminal_many_components (incl : H ≤ G) (sub : ∀ v, (H.neighborSet v).ncard ≤ 3)
    (even : ∀ v, Even (H.neighborSet v).ncard)
    {k b : ℕ} (bound : pathCapacity G k b) (heavy : b < H.edgeSet.ncard) :
    k < (activeComponents H).ncard := by
  obtain ⟨x, y, p, hp, separate, _, _, weight⟩ := terminal_path_packing incl sub even
  by_contra! small
  have h := bound _ small x y p hp separate
  rw [weight] at h
  exact heavy.not_ge h

end Erdos64
