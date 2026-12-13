module

public import Erdos64.ContactSplit

/-!
# Paths at every pair of exterior contacts of a triangle

The comparisons need no upper degree bound. The conclusion applies
to a prescribed pair, even though the third contact can lie internally
on the resulting simple path.
-/

@[expose] public section
namespace Erdos64

/-- A split into a specified pair and a singleton forces an extension
at the pair or a path closing through an edge of the original triangle. -/
theorem triangle_contact_pair {V : Type} [Fintype V] (H : SimpleGraph V)
    [DecidableRel H.Adj] (x y z : V) (hxy : x ≠ y) (hxz : x ≠ z) (hyz : y ≠ z)
    (hf : ¬ HasDyadicCycle H) (hb : OneDeficitBound (Fintype.card V + 3))
    (min2 : ∀ v, 2 ≤ H.degree v)
    (min3 : ∀ v, v ≠ x → v ≠ y → v ≠ z → 3 ≤ H.degree v)
    (avoid : ∀ (a : V), a = x ∨ a = y → ∀ (k : ℕ) (p : H.Walk a z),
      2 ≤ k → p.IsPath → p.length + 3 ≠ 2^k) :
    ∃ (k : ℕ) (p : H.Walk x y), 2 ≤ k ∧ p.IsPath ∧ p.length + 2 = 2^k := by
  classical
  let A : Finset V := {x,y}
  let B : Finset V := {z}
  have ha : A.card = 2 := by simp [A,hxy]
  have hm (v : V) : v ∈ A ↔ v = x ∨ v = y := by simp [A]
  have hn (v : V) : v ∈ B ↔ v = z := by simp [B]
  have he (v : V) : 3 - (H.degree v + (if v ∈ A then 1 else 0) +
      (if v ∈ B then 1 else 0)) = 0 := by
    have := min2 v
    by_cases h : v ∈ A
    · rw [ite_eq_left h]
      omega
    by_cases t : v ∈ B
    · rw [ite_eq_left t]
      omega
    have ht := not_or.mp (mt (hm v).mpr h)
    have := min3 v ht.1 ht.2 (mt (hn v).mpr t)
    omega
  rcases contact_split_paths H A B true hf hb (by simp only [he,ha]; simp [B]) with
    ⟨k,a,b,p,hk,hab,hne,hp,hl⟩ | ⟨_,k,a,b,p,hk,h1,h2,hp,hl⟩ |
    ⟨k,a,b,u,v,p,q,_,_,_,hu,hv,_,_,hs,_⟩
  · rcases hab with ⟨h1,h2⟩ | ⟨h1,h2⟩
    · rcases (hm a).mp h1 with rfl | rfl <;> rcases (hm b).mp h2 with rfl | rfl
      · exact (hne rfl).elim
      · exact ⟨k,p,hk,hp,hl⟩
      · exact ⟨k,p.reverse,hk,hp.reverse,by rwa [SimpleGraph.Walk.length_reverse]⟩
      · exact (hne rfl).elim
    · exact (hne (((hn a).mp h1).trans ((hn b).mp h2).symm)).elim
  · obtain rfl := (hn b).mp h2
    exact (avoid a ((hm a).mp h1) k p hk hp hl).elim
  · have eq : u = v := ((hn u).mp hu).trans ((hn v).mp hv).symm
    subst v
    exact (List.disjoint_left.mp hs p.end_mem_support q.end_mem_support).elim


/-- Give a designated contact to both new vertices. This allows a
degree deficit elsewhere in the exterior. The common contact forces
one of two disjoint crossing paths to be trivial. -/
theorem triangle_contact_at {V : Type} [Fintype V] [DecidableEq V] (H : SimpleGraph V)
    [DecidableRel H.Adj] (x y z : V) (hxy : x ≠ y) (hxz : x ≠ z) (hyz : y ≠ z)
    (hf : ¬ HasDyadicCycle H) (hb : OneDeficitBound (Fintype.card V + 3))
    (hd : (∑ v : V, (3 - (H.degree v + (if v ∈ ({x,y} : Finset V) then 1 else 0) +
      (if v ∈ ({x,z} : Finset V) then 1 else 0)))) ≤ 1)
    (avoid3 : ∀ (a b : V), (a = x ∨ a = y) → (b = x ∨ b = z) → a ≠ b →
      ∀ (k : ℕ) (p : H.Walk a b), 2 ≤ k → p.IsPath → p.length + 3 ≠ 2^k)
    (avoid4 : ∀ (k : ℕ) (p : H.Walk y z), 2 ≤ k → p.IsPath → p.length + 4 ≠ 2^k) :
    ∃ (k : ℕ) (v : V) (p : H.Walk x v),
      2 ≤ k ∧ (v = y ∨ v = z) ∧ p.IsPath ∧ p.length + 2 = 2^k := by
  let A : Finset V := {x,y}
  let B : Finset V := {x,z}
  have ca : A.card = 2 := by simp [A,hxy]
  have cb : B.card = 2 := by simp [B,hxz]
  have ha (v : V) : v ∈ A ↔ v = x ∨ v = y := by simp [A]
  have hb' (v : V) : v ∈ B ↔ v = x ∨ v = z := by simp [B]
  rcases contact_split_paths H A B true hf hb (by rw [ca,cb]; simpa [A,B] using hd) with
    ⟨k,a,b,p,hk,hab,hne,hp,hl⟩ | ⟨_,k,a,b,p,hk,h1,h2,hp,hl⟩ |
    ⟨k,a,b,u,v,p,q,hk,h1,h2,h3,h4,hp,hq,hs,hl⟩
  · have hcases : (a = x ∧ (b = y ∨ b = z)) ∨ (b = x ∧ (a = y ∨ a = z)) := by
      simp only [ha,hb'] at hab
      grind
    rcases hcases with ⟨rfl,h⟩ | ⟨rfl,h⟩
    · exact ⟨k,b,p,hk,h,hp,hl⟩
    · exact ⟨k,a,p.reverse,hk,h,hp.reverse,by rwa [SimpleGraph.Walk.length_reverse]⟩
  · by_cases e : a = b
    · have hn := (hp.nil_iff_eq.mpr e).length_eq_zero
      have h4 : 2^2 ≤ (2:ℕ)^k := Nat.pow_le_pow_right (by decide) hk
      omega
    exact (avoid3 a b ((ha _).mp h1) ((hb' _).mp h2) e k p hk hp hl).elim
  · have hab : a ≠ b := by
      rintro rfl
      exact List.disjoint_left.mp hs p.start_mem_support q.start_mem_support
    have huv : u ≠ v := by
      rintro rfl
      exact List.disjoint_left.mp hs p.end_mem_support q.end_mem_support
    have hav : a ≠ v := by
      rintro rfl
      exact List.disjoint_left.mp hs p.start_mem_support q.end_mem_support
    have hub : u ≠ b := by
      rintro rfl
      exact List.disjoint_left.mp hs p.end_mem_support q.start_mem_support
    have e : (a = x ∧ u = x ∧ b = y ∧ v = z) ∨
        (b = x ∧ v = x ∧ a = y ∧ u = z) := by
      simp only [ha,hb'] at h1 h2 h3 h4
      grind
    rcases e with ⟨rfl,e1,rfl,rfl⟩ | ⟨rfl,e1,rfl,rfl⟩
    · have hn := (hp.nil_iff_eq.mpr e1.symm).length_eq_zero
      exact (avoid4 k q hk hq (by omega)).elim
    · have hn := (hq.nil_iff_eq.mpr e1.symm).length_eq_zero
      exact (avoid4 k p hk hp (by omega)).elim

end Erdos64
