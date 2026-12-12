module

public import Minimality

/-!
# Intersections of complementary simple paths

Two paths between distinct endpoints with total length a power of two
must meet in their interiors in any graph without a dyadic cycle.
The converse follows by cutting a simple cycle at opposite vertices.
-/

@[expose] public section

namespace Erdos64

variable {V : Type*} {G : SimpleGraph V} {a b : V} {k : ℕ} {p q : G.Walk a b}

/-- A shared element of the tails of the two oriented path supports is
an interior vertex, as each path is simple. -/
private theorem shared_interior (hp : p.IsPath) (hq : q.IsPath)
    {x : V} (hx : x ∈ p.support.tail) (hy : x ∈ q.reverse.support.tail) :
    x ≠ a ∧ x ≠ b ∧ x ∈ p.support ∧ x ∈ q.support := by
  have hp' := hp.support_nodup
  have hq' := hq.reverse.support_nodup
  rw [← p.cons_tail_support, List.nodup_cons] at hp'
  rw [← q.reverse.cons_tail_support, List.nodup_cons] at hq'
  refine ⟨fun h => hp'.1 (h ▸ hx), fun h => hq'.1 (h ▸ hy),
    p.mem_support_iff.mpr (.inr hx), ?_⟩
  simpa using (q.reverse.mem_support_iff.mpr (.inr hy))

/-- Closing two internally disjoint paths of total length at least three
gives an actual simple cycle, even if one of the paths is a single edge. -/
theorem isCycle_of_disjoint_paths (hp : p.IsPath) (hq : q.IsPath)
    (hlen : 3 ≤ p.length + q.length)
    (hsep : ¬ ∃ x, x ≠ a ∧ x ≠ b ∧ x ∈ p.support ∧ x ∈ q.support) :
    (p.append q.reverse).IsCycle := by
  apply hp.isCycle_append hq.reverse
  · intro x hx hy
    exact hsep ⟨x, shared_interior hp hq hx hy⟩
  · rw [q.length_reverse]
    omega

/-- The complementary-length condition concerns all simple paths, with no
assumptions on degree, distance, or optimality of the graph. -/
theorem path_conflict (hf : ¬ HasDyadicCycle G) (_hab : a ≠ b)
    (hp : p.IsPath) (hq : q.IsPath) (hk : 2 ≤ k) (hs : p.length + q.length = 2 ^ k) :
    ∃ x, x ≠ a ∧ x ≠ b ∧ x ∈ p.support ∧ x ∈ q.support := by
  by_contra hsep
  have hlen : 3 ≤ p.length + q.length := by
    rw [hs]
    exact le_trans (show 3 ≤ 2^2 by decide) (Nat.pow_le_pow_right (by decide) hk)
  exact hf ⟨k,a,p.append q.reverse,hk,isCycle_of_disjoint_paths hp hq hlen hsep,
    by simpa only [SimpleGraph.Walk.length_append, SimpleGraph.Walk.length_reverse] using hs⟩

/-- For any fixed power of two at least two, the interiors of simple paths
of that length between fixed distinct endpoints are pairwise intersecting. -/
theorem dyadic_path_conflict (hf : ¬ HasDyadicCycle G) (hab : a ≠ b)
    (hp : p.IsPath) (hq : q.IsPath) (hk : 1 ≤ k)
    (hp' : p.length = 2 ^ k) (hq' : q.length = 2 ^ k) :
    ∃ x, x ≠ a ∧ x ≠ b ∧ x ∈ p.support ∧ x ∈ q.support := by
  apply path_conflict hf hab hp hq (k := k+1) (by omega)
  rw [hp',hq',pow_succ, Nat.mul_two]

/-- Split at any interior index of a simple cycle. The endpoints are
distinct and both resulting paths have exactly the prescribed lengths. -/
theorem split_cycle_paths {c : G.Walk a a} (hc : c.IsCycle)
    {s : ℕ} (hs : 0 < s) (ht : s < c.length) :
    ∃ (b : V) (p q : G.Walk a b), a ≠ b ∧ p.IsPath ∧ q.IsPath ∧
      p.length = s ∧ q.length = c.length - s ∧
      ¬ ∃ x, x ≠ a ∧ x ≠ b ∧ x ∈ p.support ∧ x ∈ q.support := by
  have hab : a ≠ c.getVert s := by
    intro he
    have h := hc.getVert_injOn' (x₁ := 0) (x₂ := s) (by simp)
      (by simp only [Set.mem_ofPred_eq]; omega) (c.getVert_zero.trans he)
    omega
  refine ⟨c.getVert s,c.take s,(c.drop s).reverse,hab,hc.isPath_take ht,
    (hc.isPath_drop hs).reverse, by rw [c.take_length, min_eq_left ht.le],
    by rw [SimpleGraph.Walk.length_reverse,c.drop_length],?_⟩
  rintro ⟨x,hxa,hxb,hxp,hxq⟩
  have h := hc.support_nodup
  rw [← c.append_take_drop_eq s, SimpleGraph.Walk.tail_support_append] at h
  have hdis := List.disjoint_of_nodup_append h
  have hxq' : x ∈ (c.drop s).support := by simpa using hxq
  exact hdis (((c.take s).mem_support_iff.mp hxp).resolve_left hxa)
    (((c.drop s).mem_support_iff.mp hxq').resolve_left hxb)

/-- An exact reformulation using only simple paths of *equal* dyadic
length. The reverse implication takes the two halves of a cycle. -/
theorem no_dyadic_iff_path_conflict :
    ¬ HasDyadicCycle G ↔
      ∀ {a b : V} {k : ℕ} {p q : G.Walk a b}, a ≠ b → p.IsPath → q.IsPath →
        1 ≤ k → p.length = 2 ^ k → q.length = 2 ^ k →
        ∃ x, x ≠ a ∧ x ≠ b ∧ x ∈ p.support ∧ x ∈ q.support := by
  constructor
  · intro hf _ _ _ _ _
    exact dyadic_path_conflict hf
  · rintro h ⟨k,a,c,hk,hc,hl⟩
    obtain ⟨j,rfl⟩ : ∃ j, k = j+1 := ⟨k-1,by omega⟩
    rw [pow_succ,Nat.mul_two] at hl
    have hj : 0 < 2^j := by positivity
    obtain ⟨b,p,q,hab,hp,hq,hp',hq',hsep⟩ := split_cycle_paths hc hj (by omega)
    exact hsep (h hab hp hq (k := j) (by omega) hp' (by omega))

end Erdos64
