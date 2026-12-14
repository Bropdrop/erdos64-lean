module

public import Erdos64.PathIntersection

/-!
# Recombining shifted cycles at a common turn

Orient each cycle from the start of the turn. After cutting at a second
common vertex, the two complementary paths either meet away from *both*
initial arcs, or combine into a simple cycle. We record the full support
and edge set of the new cycle. Equal lengths of the removed arcs are
unnecessary for the general result.
-/

@[expose] public section

namespace Erdos64
open SimpleGraph

variable {V : Type*} {G : SimpleGraph V} {a : V} {p q : G.Walk a a}

private theorem outside_initial (hp : p.IsCycle) (s : ℕ)
    {x : V} (hx : x ∈ (p.drop s).support) (ha : x ≠ a) (he : x ≠ p.getVert s) :
    x ∈ p.support ∧ x ∉ (p.take s).support := by
  have h := hp.support_nodup
  rw [← p.append_take_drop_eq s, Walk.tail_support_append] at h
  refine ⟨?_,fun hy => List.disjoint_of_nodup_append h
    (((p.take s).mem_support_iff.mp hy).resolve_left ha)
    (((p.drop s).mem_support_iff.mp hx).resolve_left he)⟩
  rw [← p.append_take_drop_eq s, Walk.mem_support_append_iff]
  exact .inr hx

/-- Either both complementary paths meet outside both initial arcs,
or they yield an actual cycle on precisely their combined edges.
The lower bound on the remainder excludes the case of twice one edge. -/
theorem shifted_recombine (hp : p.IsCycle) (hq : q.IsCycle) (s t : ℕ)
    (hs : 0 < s) (ht : 0 < t) (hs' : s < p.length) (ht' : t < q.length)
    (finish : p.getVert s = q.getVert t)
    (size : s + t + 3 ≤ p.length + q.length) :
    (∃ x, x ∈ p.support ∧ x ∈ q.support ∧
      x ∉ (p.take s).support ∧ x ∉ (q.take t).support) ∨
    ∃ w : G.Walk (p.getVert s) (p.getVert s), w.IsCycle ∧
      w.length + s + t = p.length + q.length ∧
      (∀ x, x ∈ w.support ↔ x ∈ (p.drop s).support ∨ x ∈ (q.drop t).support) ∧
      (∀ e, e ∈ w.edges ↔ e ∈ (p.drop s).edges ∨ e ∈ (q.drop t).edges) := by
  let r := (q.drop t).copy finish.symm rfl
  have hr : r.IsPath := by
    rw [Walk.isPath_def, show r = _ from rfl, Walk.support_copy]
    exact (hq.isPath_drop ht).support_nodup
  have hrlen : r.length = q.length - t := by simp [r,Walk.drop_length]
  by_cases H : ∃ x, x ≠ p.getVert s ∧ x ≠ a ∧ x ∈ (p.drop s).support ∧ x ∈ r.support
  · obtain ⟨x,he,ha,hx,hy⟩ := H
    rw [show r = _ from rfl, Walk.support_copy] at hy
    obtain ⟨hxp,hx'⟩ := outside_initial hp s hx ha he
    obtain ⟨hxq,hy'⟩ := outside_initial hq t hy ha (by rwa [← finish])
    exact .inl ⟨x,hxp,hxq,hx',hy'⟩
  · right
    refine ⟨(p.drop s).append r.reverse,
      isCycle_of_disjoint_paths (hp.isPath_drop hs) hr ?_ H, ?_, ?_, ?_⟩
    · rw [Walk.drop_length, hrlen]
      omega
    · rw [Walk.length_append, Walk.length_reverse, Walk.drop_length, hrlen]
      omega
    · intro x
      simp [Walk.mem_support_append_iff,r]
    · intro e
      simp [r]

/-- At any two shifts and powers, the length equation forces a further
meeting outside *both* designated arcs in a dyadic-free graph. -/
theorem shifted_conflict (free : ¬ HasDyadicCycle G) (hp : p.IsCycle) (hq : q.IsCycle)
    (s t i j k l m : ℕ) (hs : 0 < s) (ht : 0 < t)
    (hs' : s < p.length) (ht' : t < q.length) (finish : p.getVert s = q.getVert t)
    (plen : p.length = 2^k + i) (qlen : q.length = 2^l + j)
    (hm : 2 ≤ m) (target : 2^k + i + (2^l + j) = 2^m + s + t) :
    ∃ x, x ∈ p.support ∧ x ∈ q.support ∧
      x ∉ (p.take s).support ∧ x ∉ (q.take t).support := by
  have low : 4 ≤ 2^m := Nat.pow_le_pow_right (by decide : 0 < 2) hm
  rcases shifted_recombine hp hq s t hs ht hs' ht' finish (by omega) with h|⟨w,hw,he,_⟩
  · exact h
  · exact (free ⟨m,_,w,hm,hw,by omega⟩).elim

/-- Equal power parts and arbitrary offsets. The lengths of the deleted
arcs may differ if their sum is the sum of the offsets. All shared
vertices must lie in the union of those arcs. -/
theorem shifted_dyadic (hp : p.IsCycle) (hq : q.IsCycle) (s t i j k : ℕ)
    (hs : 0 < s) (ht : 0 < t) (hs' : s < p.length) (ht' : t < q.length)
    (finish : p.getVert s = q.getVert t)
    (overlap : ∀ x ∈ p.support, x ∈ q.support →
      x ∈ (p.take s).support ∨ x ∈ (q.take t).support)
    (hk : 1 ≤ k) (plen : p.length = 2^k + i) (qlen : q.length = 2^k + j)
    (balance : i + j = s + t) :
    ∃ w : G.Walk (p.getVert s) (p.getVert s), w.IsCycle ∧ w.length = 2^(k+1) ∧
      ∀ e, e ∈ w.edges ↔ e ∈ (p.drop s).edges ∨ e ∈ (q.drop t).edges := by
  have low : 2 ≤ 2^k := Nat.pow_le_pow_right (by decide : 0 < 2) hk
  rcases shifted_recombine hp hq s t hs ht hs' ht' finish (by omega) with
    ⟨x,hx,hy,hx',hy'⟩ | ⟨w,hw,he,_,hedge⟩
  · exact ((overlap x hx hy).elim hx' hy').elim
  · exact ⟨w,hw,by rw [pow_succ]; omega,hedge⟩

/-- For two simple cycles sharing exactly one consecutive path, offsets
two and four require a common path of length two, three or four according
to the pair of offsets. The complementary cycle has twice the power. -/
theorem shifted_cycles (hp : p.IsCycle) (hq : q.IsCycle) (s k : ℕ)
    (common : ∀ u ≤ s, p.getVert u = q.getVert u)
    (exactly : ∀ x ∈ p.support, x ∈ q.support → x ∈ (p.take s).support)
    (hk : 2 ≤ k)
    (lengths :
      (s = 2 ∧ p.length = 2^k + 2 ∧ q.length = 2^k + 2) ∨
      (s = 3 ∧ p.length = 2^k + 2 ∧ q.length = 2^k + 4) ∨
      (s = 3 ∧ p.length = 2^k + 4 ∧ q.length = 2^k + 2) ∨
      (s = 4 ∧ p.length = 2^k + 4 ∧ q.length = 2^k + 4)) :
    HasDyadicCycle G := by
  have low : 4 ≤ 2^k := Nat.pow_le_pow_right (by decide : 0 < 2) hk
  have h (i j : ℕ) (hi : p.length = 2^k + i) (hj : q.length = 2^k + j)
      (hs : i+j = s+s) : HasDyadicCycle G := by
    obtain ⟨w,hw,hl,_⟩ := shifted_dyadic hp hq s s i j k (by omega) (by omega)
      (by omega) (by omega) (common _ le_rfl)
      (fun x hx hy => .inl (exactly x hx hy)) (by omega) hi hj hs
    exact ⟨k+1,_,w,by omega,hw,hl⟩
  rcases lengths with ⟨rfl,hi,hj⟩|⟨rfl,hi,hj⟩|⟨rfl,hi,hj⟩|⟨rfl,hi,hj⟩ <;>
    exact h _ _ hi hj rfl

end Erdos64
