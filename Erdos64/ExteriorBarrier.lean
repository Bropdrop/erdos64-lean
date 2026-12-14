module

public import Erdos64.PathIntersection

/-!
# Exterior paths forced apart by complementary lengths

If two outgoing walks meet, join prefixes at that vertex and erase
loops. The surviving path still has at least two edges since no
edge in either prefix joins the two starting vertices. The
complementary path inside the region would give a dyadic cycle.
-/

@[expose] public section
namespace Erdos64

open SimpleGraph Finset

private theorem edge_of_length_one {V : Type} {G : SimpleGraph V} {u v : V}
    (s : G.Walk u v) (h : s.length = 1) : s(u, v) ∈ s.edges := by
  cases s with
  | nil => simp at h
  | cons _ t => cases t <;> simp_all

/-- The two exterior walks need not themselves be simple. -/
theorem exterior_barrier {V : Type} (G : SimpleGraph V) (B : Set V) (R : ℕ)
    (u v a b : V) (p : G.Walk u a) (q : G.Walk v b)
    (free : ¬ HasDyadicCycle G) (hu : u ∈ B) (hv : v ∈ B) (hne : u ≠ v)
    (close : ∀ d : ℕ, 2 ≤ d → d ≤ R → ∃ (k : ℕ) (s : G.Walk u v),
      2 ≤ k ∧ s.IsPath ∧ (∀ z ∈ s.support, z ∈ B) ∧ s.length + d = 2^k)
    (hp : ∀ z ∈ p.support.tail, z ∉ B) (hq : ∀ z ∈ q.support.tail, z ∉ B)
    (short : p.length + q.length ≤ R) : p.support.Disjoint q.support := by
  classical
  intro x hx hy
  let t := (p.takeUntil x hx).append (q.takeUntil x hy).reverse
  have hi : t.bypass.length ≤ R := by
    apply t.length_bypass_le_length.trans
    dsimp only [t]
    rw [Walk.length_append, Walk.length_reverse]
    exact (Nat.add_le_add (p.length_takeUntil_le_length hx)
      (q.length_takeUntil_le_length hy)).trans short
  have lo : 2 ≤ t.bypass.length := by
    have pos : t.bypass.length ≠ 0 := fun e => hne (Walk.eq_of_length_eq_zero e)
    by_contra h
    have e := t.edges_bypass_subset_edges (edge_of_length_one t.bypass (by omega))
    dsimp only [t] at e
    rw [Walk.edges_append, List.mem_append, Walk.edges_reverse, List.mem_reverse] at e
    rcases e with ep | eq
    · have mem := p.snd_mem_support_of_mem_edges (p.edges_takeUntil_subset_edges hx ep)
      exact hp v ((p.mem_support_iff.mp mem).resolve_left hne.symm) hv
    · have mem := q.fst_mem_support_of_mem_edges (q.edges_takeUntil_subset_edges hy eq)
      exact hq u ((q.mem_support_iff.mp mem).resolve_left hne) hu
  obtain ⟨k,s,hk,hs,hB,sum⟩ := close _ lo hi
  obtain ⟨z,hzu,hzv,hzs,hzt⟩ := path_conflict free hne hs t.bypass_isPath hk sum
  have mem := t.support_bypass_subset_support hzt
  dsimp only [t] at mem
  rw [Walk.mem_support_append_iff, Walk.support_reverse, List.mem_reverse] at mem
  rcases mem with ep | eq
  · exact hp z ((p.mem_support_iff.mp (p.support_takeUntil_subset_support hx ep)).resolve_left
      hzu) (hB z hzs)
  · exact hq z ((q.mem_support_iff.mp (q.support_takeUntil_subset_support hy eq)).resolve_left
      hzv) (hB z hzs)

/-- A family of simple paths with these pairwise barriers must occupy
at least the sum of their lengths in vertices outside B. -/
theorem exterior_packing {V : Type} [Fintype V] (G : SimpleGraph V) (B A : Finset V)
    (finish : V → V) (p : ∀ u, G.Walk u (finish u))
    (free : ¬ HasDyadicCycle G) (sub : A ⊆ B)
    (paths : ∀ u ∈ A, (p u).IsPath) (leave : ∀ u ∈ A, ∀ z ∈ (p u).support.tail, z ∉ B)
    (close : ∀ u ∈ A, ∀ v ∈ A, u ≠ v → ∀ d : ℕ, 2 ≤ d → d ≤ (p u).length + (p v).length →
      ∃ (k : ℕ) (s : G.Walk u v), 2 ≤ k ∧ s.IsPath ∧ (∀ z ∈ s.support, z ∈ B) ∧
        s.length + d = 2^k) :
    B.card + (∑ u ∈ A, (p u).length) ≤ Fintype.card V := by
  classical
  let outside (u : V) := (p u).support.tail.toFinset
  have sep : (A : Set V).PairwiseDisjoint outside := by
    intro u hu v hv hne
    have h := exterior_barrier G (B : Set V) _ u v _ _ (p u) (p v)
      free (sub hu) (sub hv) hne (close u hu v hv hne) (leave u hu) (leave v hv) le_rfl
    apply Finset.disjoint_left.mpr
    intro z hz hz'
    exact h ((p u).mem_support_iff.mpr (.inr (List.mem_toFinset.mp hz)))
      ((p v).mem_support_iff.mpr (.inr (List.mem_toFinset.mp hz')))
  have away : Disjoint B (A.biUnion outside) := by
    apply Finset.disjoint_left.mpr
    intro z hz h
    obtain ⟨u, hu, hzu⟩ := mem_biUnion.mp h
    exact leave u hu z (List.mem_toFinset.mp hzu) hz
  have size (u : V) (hu : u ∈ A) : (outside u).card = (p u).length := by
    dsimp only [outside]
    rw [List.toFinset_card_of_nodup (paths u hu).support_nodup.tail,
      List.length_tail, Walk.length_support, Nat.add_sub_cancel]
  have h := (B ∪ A.biUnion outside).card_le_univ
  rwa [card_union_of_disjoint away, card_biUnion sep, sum_congr rfl size] at h

end Erdos64
