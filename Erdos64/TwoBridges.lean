module

public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Data.Nat.Dist
import Erdos64.PathIntersection

/-!
# Two exterior routes across disjoint intervals

The first two contacts are ordered. Either order of the last two works.
Only the prefix ending at the last contact has to be simple, so the
ambient walk may be a path or a cycle opened at a chosen vertex.
-/

@[expose] public section
namespace Erdos64
open SimpleGraph

private theorem interval_forward {V : Type} {G : SimpleGraph V} {a b : V}
    (A : G.Walk a b) (i j : ℕ) (ij : i ≤ j) (last : j ≤ A.length)
    (simple : (A.take j).IsPath) :
    ∃ p : G.Walk (A.getVert i) (A.getVert j),
      p.IsPath ∧ p.length = j - i ∧
      ∀ z, z ∈ p.support ↔ ∃ t, i ≤ t ∧ t ≤ j ∧ A.getVert t = z := by
  have eq : (A.take j).getVert i = A.getVert i := by
    rw [Walk.take_getVert, inf_eq_right.mpr ij]
  have length : ((A.take j).drop i).length = j - i := by
    rw [Walk.drop_length, Walk.take_length, min_eq_left last]
  refine ⟨((A.take j).drop i).copy eq rfl, (Walk.isPath_copy _ _ _).mpr (simple.drop i),
    by rw [Walk.length_copy, length], ?_⟩
  intro z
  rw [Walk.support_copy, Walk.mem_support_iff_exists_getVert]
  constructor
  · rintro ⟨t, et, ht⟩
    rw [length] at ht
    rw [Walk.drop_getVert, Walk.take_getVert, inf_eq_right.mpr (show i+t ≤ j by omega)] at et
    exact ⟨i+t, by omega, by omega, et⟩
  · rintro ⟨t, it, tj, et⟩
    refine ⟨t-i, ?_, by rw [length]; omega⟩
    rw [Walk.drop_getVert, Walk.take_getVert, Nat.add_sub_of_le it, inf_eq_right.mpr tj, et]

private theorem interval_either {V : Type} {G : SimpleGraph V} {a b : V}
    (A : G.Walk a b) (i j : ℕ) (last : max i j ≤ A.length)
    (simple : (A.take (max i j)).IsPath) :
    ∃ p : G.Walk (A.getVert i) (A.getVert j),
      p.IsPath ∧ p.length = Nat.dist i j ∧
      ∀ z, z ∈ p.support ↔ ∃ t, min i j ≤ t ∧ t ≤ max i j ∧ A.getVert t = z := by
  rcases le_total i j with ij | ji
  · rw [max_eq_right ij] at last simple
    rw [min_eq_left ij, max_eq_right ij, Nat.dist_eq_sub_of_le ij]
    exact interval_forward A i j ij last simple
  · rw [max_eq_left ji] at last simple
    rw [min_eq_right ji, max_eq_left ji, Nat.dist_eq_sub_of_le_right ji]
    obtain ⟨p, hp, lp, sp⟩ := interval_forward A j i ji last simple
    exact ⟨p.reverse, hp.reverse, by rw [Walk.length_reverse, lp], fun z => by simpa using sp z⟩

private theorem join_at_contact {V : Type} {G : SimpleGraph V} {a b c : V}
    {p : G.Walk a b} {q : G.Walk b c} (hp : p.IsPath) (hq : q.IsPath)
    (meet : ∀ z ∈ p.support, z ∈ q.support → z = b) :
    (p.append q).IsPath := by
  refine (Walk.isPath_append _ _).mpr ⟨hp, hq.tail, ?_⟩
  intro z hz hz'
  have e := meet z hz (List.mem_of_mem_tail hz')
  have nodup := hq.support_nodup
  rw [← q.cons_tail_support, List.nodup_cons] at nodup
  exact nodup.1 (e ▸ hz')

private theorem close_intervals {V : Type} {G : SimpleGraph V} {a b c d : V}
    (S : List V) {u : G.Walk a b} {v : G.Walk c d}
    {p : G.Walk a c} {q : G.Walk b d}
    (hu : u.IsPath) (hv : v.IsPath) (lu : 0 < u.length) (lv : 0 < v.length)
    (hp : p.IsPath) (hq : q.IsPath) (sep : p.support.Disjoint q.support)
    (offp : ∀ z ∈ p.support, z ∈ S → z = a ∨ z = c)
    (offq : ∀ z ∈ q.support, z ∈ S → z = b ∨ z = d)
    (disj : u.support.Disjoint v.support)
    (inside_u : ∀ z ∈ u.support, z ∈ S) (inside_v : ∀ z ∈ v.support, z ∈ S) :
    ∃ w : G.Walk a a, w.IsCycle ∧
      w.length = u.length + v.length + p.length + q.length ∧
      ∀ z, z ∈ w.support ↔ z ∈ p.support ∨ z ∈ q.support ∨
        z ∈ u.support ∨ z ∈ v.support := by
  have left : (u.append q).IsPath := join_at_contact hu hq fun z zu zq =>
    (offq z zq (inside_u z zu)).resolve_right (fun e => disj zu (e.symm ▸ v.end_mem_support))
  have right : (p.append v).IsPath := join_at_contact hp hv fun z zp zv =>
    (offp z zp (inside_v z zv)).resolve_left (fun e => disj (e.symm ▸ u.start_mem_support) zv)
  refine ⟨(u.append q).append (p.append v).reverse, isCycle_of_disjoint_paths left right ?_ ?_,
    ?_, ?_⟩
  · have pos : 0 < p.length := by
      by_contra! h
      have e := p.getVert_length
      rw [show p.length = 0 by omega, p.getVert_zero] at e
      exact disj u.start_mem_support (e.symm ▸ v.start_mem_support)
    rw [Walk.length_append, Walk.length_append]
    omega
  · rintro ⟨z, zi, zl, zuq, zpv⟩
    rcases (Walk.mem_support_append_iff _ _).mp zuq with zu | zq <;>
      rcases (Walk.mem_support_append_iff _ _).mp zpv with zp | zv
    · exact (offp z zp (inside_u z zu)).elim zi (fun e => disj zu (e.symm ▸ v.start_mem_support))
    · exact disj zu zv
    · exact sep zp zq
    · exact (offq z zq (inside_v z zv)).elim (fun e => disj (e.symm ▸ u.end_mem_support) zv) zl
  · rw [Walk.length_append, Walk.length_append, Walk.length_reverse, Walk.length_append]
    omega
  · intro z
    simp only [Walk.mem_support_append_iff, Walk.support_reverse, List.mem_reverse, or_assoc, or_left_comm]

/-- For four distinct contacts with both left contacts before both right
contacts, the two exterior paths and the two intervening intervals give
one simple cycle. The support equality excludes all unintended vertices.
For a path use `hA.take _` for `simple`. For a cycle use `hA.isPath_take`
with the last contact strictly before the final return. -/
theorem two_bridges {V : Type} (G : SimpleGraph V) {a b : V}
    (A : G.Walk a b) (i j k l : ℕ)
    (ij : i < j) (gap : j < min k l) (kl : k ≠ l)
    (last : max k l ≤ A.length) (simple : (A.take (max k l)).IsPath)
    (p : G.Walk (A.getVert i) (A.getVert k))
    (q : G.Walk (A.getVert j) (A.getVert l))
    (hp : p.IsPath) (hq : q.IsPath) (sep : p.support.Disjoint q.support)
    (offp : ∀ z ∈ p.support, z ∈ A.support → z = A.getVert i ∨ z = A.getVert k)
    (offq : ∀ z ∈ q.support, z ∈ A.support → z = A.getVert j ∨ z = A.getVert l) :
    ∃ c : G.Walk (A.getVert i) (A.getVert i), c.IsCycle ∧
      c.length = (j - i) + Nat.dist k l + p.length + q.length ∧
      ∀ z, z ∈ c.support ↔ z ∈ p.support ∨ z ∈ q.support ∨
        (∃ t, i ≤ t ∧ t ≤ j ∧ A.getVert t = z) ∨
        (∃ t, min k l ≤ t ∧ t ≤ max k l ∧ A.getVert t = z) := by
  have short : (A.take j).IsPath := by
    have h := simple.take j
    rwa [Walk.take_take, Walk.isPath_copy, show min (max k l) j = j by omega] at h
  obtain ⟨u, hu, lu, su⟩ := interval_forward A i j ij.le (by omega) short
  obtain ⟨v, hv, lv, sv⟩ := interval_either A k l last simple
  have disj : u.support.Disjoint v.support := by
    intro z zu zv
    obtain ⟨r, _, rj, er⟩ := (su z).mp zu
    obtain ⟨s, ks, sl, es⟩ := (sv z).mp zv
    have eq : (A.take (max k l)).getVert r = (A.take (max k l)).getVert s := by
      rw [Walk.take_getVert, Walk.take_getVert, inf_eq_right.mpr (show r ≤ max k l by omega),
        inf_eq_right.mpr sl, er, es]
    have e := simple.getVert_injOn (x₁ := r) (x₂ := s)
      (by rw [Set.mem_ofPred_eq, Walk.take_length]; omega)
      (by rw [Set.mem_ofPred_eq, Walk.take_length]; omega) eq
    omega
  have inside_u (z) (hz : z ∈ u.support) : z ∈ A.support := by
    obtain ⟨r, _, _, rfl⟩ := (su z).mp hz
    exact A.getVert_mem_support r
  have inside_v (z) (hz : z ∈ v.support) : z ∈ A.support := by
    obtain ⟨s, _, _, rfl⟩ := (sv z).mp hz
    exact A.getVert_mem_support s
  obtain ⟨c, hc, lc, sc⟩ := close_intervals A.support hu hv (by omega)
    (by rw [lv]; unfold Nat.dist; omega) hp hq sep offp offq disj inside_u inside_v
  exact ⟨c, hc, by rw [lc, lu, lv], fun z => by rw [sc, su, sv]⟩

/-- For alternating pairs on a cycle we can retain the complementary
arcs instead. This second cycle uses the wraparound arc from l to i.
All lengths are edge counts in the original graph. -/
theorem two_bridges_complement {V : Type} (G : SimpleGraph V) {a : V}
    (A : G.Walk a a) (simple : A.IsCycle) (i j k l : ℕ)
    (ij : i < j) (jk : j < k) (kl : k < l) (last : l < A.length)
    (p : G.Walk (A.getVert i) (A.getVert k))
    (q : G.Walk (A.getVert j) (A.getVert l))
    (hp : p.IsPath) (hq : q.IsPath) (sep : p.support.Disjoint q.support)
    (offp : ∀ z ∈ p.support, z ∈ A.support → z = A.getVert i ∨ z = A.getVert k)
    (offq : ∀ z ∈ q.support, z ∈ A.support → z = A.getVert j ∨ z = A.getVert l) :
    ∃ c : G.Walk (A.getVert j) (A.getVert j), c.IsCycle ∧
      c.length = A.length - (j - i) - (l - k) + p.length + q.length ∧
      ∀ z, z ∈ c.support ↔ z ∈ p.support ∨ z ∈ q.support ∨
        (∃ t, j ≤ t ∧ t ≤ k ∧ A.getVert t = z) ∨
        z ∈ (A.drop l).support ∨ z ∈ (A.take i).support := by
  obtain ⟨u, hu, lu, su⟩ := interval_forward A j k jk.le (by omega)
    (simple.isPath_take (by omega))
  have leftIndex (z) (hz : z ∈ (A.take i).support) :
      ∃ t, t ≤ i ∧ A.getVert t = z := by
    obtain ⟨t, et, lt⟩ := Walk.mem_support_iff_exists_getVert.mp hz
    rw [Walk.take_length] at lt
    rw [Walk.take_getVert, inf_eq_right.mpr (show t ≤ i by omega)] at et
    exact ⟨t, by omega, et⟩
  have rightIndex (z) (hz : z ∈ (A.drop l).support) :
      ∃ t, l ≤ t ∧ t ≤ A.length ∧ A.getVert t = z := by
    obtain ⟨t, et, lt⟩ := Walk.mem_support_iff_exists_getVert.mp hz
    rw [Walk.drop_length] at lt
    rw [Walk.drop_getVert] at et
    exact ⟨l+t, by omega, by omega, et⟩
  let v := (A.drop l).append (A.take i)
  have hv : v.IsPath := by
    refine join_at_contact (simple.isPath_drop (by omega)) (simple.isPath_take (by omega)) ?_
    intro z zr zl
    obtain ⟨s, ls, sl, es⟩ := rightIndex z zr
    obtain ⟨t, ti, et⟩ := leftIndex z zl
    by_cases h : s = A.length
    · rw [← es, h, Walk.getVert_length]
    have e := simple.getVert_injOn' (x₁ := s) (x₂ := t)
      (by rw [Set.mem_ofPred_eq]; omega) (by rw [Set.mem_ofPred_eq]; omega) (es.trans et.symm)
    omega
  have lv : v.length = A.length - l + i := by
    unfold v
    rw [Walk.length_append, Walk.drop_length, Walk.take_length,
      min_eq_left (show i ≤ A.length by omega)]
  have disj : u.support.Disjoint v.support := by
    intro z zu zv
    obtain ⟨s, js, sk, es⟩ := (su z).mp zu
    rcases (Walk.mem_support_append_iff _ _).mp zv with zr | zl
    · obtain ⟨t, lt, tl, et⟩ := rightIndex z zr
      have e := simple.getVert_injOn (x₁ := s) (x₂ := t)
        (by rw [Set.mem_ofPred_eq]; omega) (by rw [Set.mem_ofPred_eq]; omega) (es.trans et.symm)
      omega
    · obtain ⟨t, ti, et⟩ := leftIndex z zl
      have e := simple.getVert_injOn' (x₁ := s) (x₂ := t)
        (by rw [Set.mem_ofPred_eq]; omega) (by rw [Set.mem_ofPred_eq]; omega) (es.trans et.symm)
      omega
  have inside_u (z) (hz : z ∈ u.support) : z ∈ A.support := by
    obtain ⟨s, _, _, rfl⟩ := (su z).mp hz
    exact A.getVert_mem_support s
  have inside_v (z) (hz : z ∈ v.support) : z ∈ A.support := by
    rcases (Walk.mem_support_append_iff _ _).mp hz with zr | zl
    · obtain ⟨t, _, _, rfl⟩ := rightIndex z zr
      exact A.getVert_mem_support t
    · obtain ⟨t, _, rfl⟩ := leftIndex z zl
      exact A.getVert_mem_support t
  obtain ⟨c, hc, lc, sc⟩ := close_intervals A.support hu hv (by omega) (by omega)
    hq hp.reverse (by simpa using sep.symm) offq
    (fun z zp za => (offp z (by simpa using zp) za).symm) disj inside_u inside_v
  refine ⟨c, hc, ?_, ?_⟩
  · rw [lc, lu, lv, Walk.length_reverse]
    omega
  · intro z
    rw [sc, su, Walk.support_reverse, List.mem_reverse]
    simp only [v, Walk.mem_support_append_iff, or_assoc, or_left_comm, or_comm]

end Erdos64
