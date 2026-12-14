module

public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Data.Nat.Dist
import Erdos64.PathIntersection

/-!
# Bridge returns from paths between two disjoint rails

The contact positions on the other rail may be in either order or coincide.
The joining paths may have arbitrary lengths. Their only possible common
vertices lie on the second rail, which they meet only at their ends.
-/

@[expose] public section
namespace Erdos64
open SimpleGraph

private theorem segment_forward {V : Type} {G : SimpleGraph V} {a b : V}
    (P : G.Walk a b) (hp : P.IsPath) (i j : ℕ) (ij : i ≤ j) (hj : j ≤ P.length) :
    ∃ p : G.Walk (P.getVert i) (P.getVert j),
      p.IsPath ∧ p.length = j - i ∧ ∀ z ∈ p.support, z ∈ P.support := by
  have eq : (P.take j).getVert i = P.getVert i := by
    rw [Walk.take_getVert, inf_eq_right.mpr ij]
  refine ⟨((P.take j).drop i).copy eq rfl, ?_, ?_, ?_⟩
  · exact (Walk.isPath_copy _ _ _).mpr ((hp.take j).drop i)
  · rw [Walk.length_copy, Walk.drop_length, Walk.take_length, min_eq_left hj]
  · intro z hz
    rw [Walk.support_copy] at hz
    obtain ⟨k, hk, _⟩ := Walk.mem_support_iff_exists_getVert.mp hz
    rw [Walk.drop_getVert, Walk.take_getVert] at hk
    exact hk ▸ P.getVert_mem_support _

private theorem segment_either {V : Type} {G : SimpleGraph V} {a b : V}
    (P : G.Walk a b) (hp : P.IsPath) (i j : ℕ) (hi : i ≤ P.length) (hj : j ≤ P.length) :
    ∃ p : G.Walk (P.getVert i) (P.getVert j),
      p.IsPath ∧ p.length = Nat.dist i j ∧ ∀ z ∈ p.support, z ∈ P.support := by
  rcases le_total i j with ij | ji
  · rw [Nat.dist_eq_sub_of_le ij]
    exact segment_forward P hp i j ij hj
  · obtain ⟨p, path, len, onP⟩ := segment_forward P hp j i ji hi
    refine ⟨p.reverse, path.reverse, ?_, ?_⟩
    · rw [Walk.length_reverse, len, Nat.dist_eq_sub_of_le_right ji]
    · intro z hz
      exact onP z (by simpa using hz)

private theorem append_at_end {V : Type} {G : SimpleGraph V} {a b c : V}
    (P : G.Walk a b) (Q : G.Walk b c) (hp : P.IsPath) (hq : Q.IsPath)
    (meet : ∀ z ∈ P.support, z ∈ Q.support → z = b) :
    (P.append Q).IsPath := by
  refine (Walk.isPath_append _ _).mpr ⟨hp, hq.tail, ?_⟩
  intro z hz hz'
  have e := meet z hz (List.mem_of_mem_tail hz')
  have nodup := hq.support_nodup
  rw [← Q.cons_tail_support, List.nodup_cons] at nodup
  exact nodup.1 (e ▸ hz')

private theorem positive_arm {V : Type} {G : SimpleGraph V} {a b c d : V}
    (A : G.Walk a b) (B : G.Walk c d) (sep : A.support.Disjoint B.support)
    (u v : ℕ) (arm : G.Walk (A.getVert u) (B.getVert v)) : 0 < arm.length := by
  by_contra! h
  have eq := arm.getVert_length
  rw [show arm.length = 0 by omega, arm.getVert_zero] at eq
  exact sep (A.getVert_mem_support u) (eq.symm ▸ B.getVert_mem_support v)

/-- Two arms and the indicated segment of the second rail give a simple path
between the first-rail contacts with no other vertex of that rail. -/
theorem bridge_returns {V : Type} (G : SimpleGraph V) {a b c d : V}
    (A : G.Walk a b) (B : G.Walk c d) (sep : A.support.Disjoint B.support)
    (n : ℕ) (u v : Fin n → ℕ)
    (arm : ∀ i, G.Walk (A.getVert (u i)) (B.getVert (v i)))
    (simple : ∀ i, (arm i).IsPath)
    (onA : ∀ i z, z ∈ (arm i).support → z ∈ A.support → z = A.getVert (u i))
    (onB : ∀ i z, z ∈ (arm i).support → z ∈ B.support → z = B.getVert (v i))
    (pair : ∀ i j, i ≠ j → ∀ z ∈ (arm i).support, z ∈ (arm j).support → z ∈ B.support)
    (hB : B.IsPath) (endsB : ∀ i, v i ≤ B.length)
    (i j : Fin n) (ne : i ≠ j) :
    ∃ q : G.Walk (A.getVert (u i)) (A.getVert (u j)),
      q.IsPath ∧ q.length = (arm i).length + Nat.dist (v i) (v j) + (arm j).length ∧
      (∀ z ∈ q.support, z ∈ A.support → z = A.getVert (u i) ∨ z = A.getVert (u j)) ∧
      ∀ z ∈ q.support, z ∈ (arm i).support ∨ z ∈ B.support ∨ z ∈ (arm j).support := by
  obtain ⟨p, hp, len, inside⟩ := segment_either B hB _ _ (endsB i) (endsB j)
  have left := append_at_end (arm i) p (simple i) hp
    (fun z zi zp => onB i z zi (inside z zp))
  have right := append_at_end ((arm i).append p) (arm j).reverse left (simple j).reverse (by
    intro z ze zj
    have zm : z ∈ (arm j).support := by simpa using zj
    apply onB j z zm
    rcases (Walk.mem_support_append_iff _ _).mp ze with zi | zp
    · exact pair i j ne z zi zm
    · exact inside z zp)
  have support : ∀ z ∈ (((arm i).append p).append (arm j).reverse).support,
      z ∈ (arm i).support ∨ z ∈ B.support ∨ z ∈ (arm j).support := by
    intro z hz
    rcases (Walk.mem_support_append_iff _ _).mp hz with ze | zj
    · rcases (Walk.mem_support_append_iff _ _).mp ze with zi | zp
      · exact .inl zi
      · exact .inr (.inl (inside z zp))
    · exact .inr (.inr (by simpa using zj))
  refine ⟨_, right, ?_, ?_, support⟩
  · rw [Walk.length_append, Walk.length_append, Walk.length_reverse, len]
  · intro z hz za
    rcases support z hz with zi | zb | zj
    · exact .inl (onA i z zi za)
    · exact (sep za zb).elim
    · exact .inr (onA j z zj za)

/-- Any two ordered contacts on the first rail yield a simple cycle of the
exact sum of the two intervening rail lengths and both full arm lengths.
No relative order or distinctness is required on the second rail. -/
theorem bridge_cycles {V : Type} (G : SimpleGraph V) {a b c d : V}
    (A : G.Walk a b) (B : G.Walk c d) (sep : A.support.Disjoint B.support)
    (n : ℕ) (u v : Fin n → ℕ)
    (arm : ∀ i, G.Walk (A.getVert (u i)) (B.getVert (v i)))
    (simple : ∀ i, (arm i).IsPath)
    (onA : ∀ i z, z ∈ (arm i).support → z ∈ A.support → z = A.getVert (u i))
    (onB : ∀ i z, z ∈ (arm i).support → z ∈ B.support → z = B.getVert (v i))
    (pair : ∀ i j, i ≠ j → ∀ z ∈ (arm i).support, z ∈ (arm j).support → z ∈ B.support)
    (hB : B.IsPath) (endsB : ∀ i, v i ≤ B.length)
    (hA : A.IsPath) (endsA : ∀ i, u i ≤ A.length) (order : StrictMono u)
    (i j : Fin n) (ij : i < j) :
    ∃ c : G.Walk (A.getVert (u i)) (A.getVert (u i)), c.IsCycle ∧
      c.length = (u j - u i) + Nat.dist (v i) (v j) + (arm i).length + (arm j).length ∧
      ∀ z ∈ c.support, z ∈ A.support ∨ z ∈ B.support ∨
        z ∈ (arm i).support ∨ z ∈ (arm j).support := by
  obtain ⟨p, hp, lp, sp⟩ := segment_forward A hA _ _ (order ij).le (endsA j)
  obtain ⟨q, hq, lq, off, sq⟩ :=
    bridge_returns G A B sep n u v arm simple onA onB pair hB endsB i j ij.ne
  have la := order ij
  have li := positive_arm A B sep _ _ (arm i)
  have lj := positive_arm A B sep _ _ (arm j)
  refine ⟨p.append q.reverse, isCycle_of_disjoint_paths hp hq (by omega) ?_, ?_, ?_⟩
  · rintro ⟨z, za, zb, zp, zq⟩
    exact (off z zq (sp z zp)).elim za zb
  · rw [Walk.length_append, Walk.length_reverse, lp, lq]
    omega
  · intro z hz
    rcases (Walk.mem_support_append_iff _ _).mp hz with zp | zq
    · exact .inl (sp z zp)
    · rcases sq z (by simpa using zq) with zi | zb | zj
      · exact .inr (.inr (.inl zi))
      · exact .inr (.inl zb)
      · exact .inr (.inr (.inr zj))

/-- For a triple the correction consists of the entire middle arm and
the distance of its second-rail contact outside the interval determined
by the other two. Truncated subtraction makes this distance zero inside. -/
theorem bridge_cycle_identity {V : Type} (G : SimpleGraph V) {a b c d : V}
    (A : G.Walk a b) (B : G.Walk c d) (sep : A.support.Disjoint B.support)
    (n : ℕ) (u v : Fin n → ℕ)
    (arm : ∀ i, G.Walk (A.getVert (u i)) (B.getVert (v i)))
    (simple : ∀ i, (arm i).IsPath)
    (onA : ∀ i z, z ∈ (arm i).support → z ∈ A.support → z = A.getVert (u i))
    (onB : ∀ i z, z ∈ (arm i).support → z ∈ B.support → z = B.getVert (v i))
    (pair : ∀ i j, i ≠ j → ∀ z ∈ (arm i).support, z ∈ (arm j).support → z ∈ B.support)
    (hB : B.IsPath) (endsB : ∀ i, v i ≤ B.length)
    (hA : A.IsPath) (endsA : ∀ i, u i ≤ A.length) (order : StrictMono u)
    (i j k : Fin n) (ij : i < j) (jk : j < k) :
    ∃ p : G.Walk (A.getVert (u i)) (A.getVert (u i)),
    ∃ q : G.Walk (A.getVert (u j)) (A.getVert (u j)),
    ∃ r : G.Walk (A.getVert (u i)) (A.getVert (u i)),
      p.IsCycle ∧ q.IsCycle ∧ r.IsCycle ∧
      p.length = (u j - u i) + Nat.dist (v i) (v j) + (arm i).length + (arm j).length ∧
      q.length = (u k - u j) + Nat.dist (v j) (v k) + (arm j).length + (arm k).length ∧
      r.length = (u k - u i) + Nat.dist (v i) (v k) + (arm i).length + (arm k).length ∧
      p.length + q.length = r.length +
        2 * ((arm j).length + (min (v i) (v k) - v j) + (v j - max (v i) (v k))) := by
  have cycles := bridge_cycles G A B sep n u v arm simple onA onB pair hB endsB hA endsA order
  obtain ⟨p, hp, lp, _⟩ := cycles i j ij
  obtain ⟨q, hq, lq, _⟩ := cycles j k jk
  obtain ⟨r, hr, lr, _⟩ := cycles i k (ij.trans jk)
  have hij := order ij
  have hjk := order jk
  refine ⟨p, q, r, hp, hq, hr, lp, lq, lr, ?_⟩
  rw [lp, lq, lr]
  unfold Nat.dist
  omega

end Erdos64
