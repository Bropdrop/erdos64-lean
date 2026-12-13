module

public import Erdos64.ContactStar

/-!
# Paths forced by collapsing an arbitrary set of contacts

Count only edges inside C and from C to the designated contacts T.
If two of those edges leave the same vertex for different contacts,
they already give a path of length two. Otherwise a single new hub
preserves the counted degrees on C. Open a forced cycle at the hub
and lift its two end edges to their original contacts.
-/

@[expose] public section
namespace Erdos64
open SimpleGraph Finset

private theorem contact_ends_differ {V : Type} {G : SimpleGraph V} {x y t : V}
    {p : G.Walk x y} {k : ℕ} (free : ¬ HasDyadicCycle G)
    (hk : 2 ≤ k) (hp : p.IsPath) (len : p.length + 2 = 2^k)
    (away : t ∉ p.support) (tx : G.Adj t x) (ty : G.Adj t y) : False := by
  refine free ⟨k, t, .cons tx (p.concat ty.symm), hk, ?_, ?_⟩
  · rw [Walk.isCycle_iff_isPath_tail_and_le_length, Walk.length_cons, Walk.length_concat]
    simp only [Walk.tail_cons, Walk.getVert_cons_succ, Walk.isPath_copy]
    have := Nat.pow_le_pow_right (by decide : 0 < 2) hk
    exact ⟨hp.concat away _, by omega⟩
  · rw [Walk.length_cons, Walk.length_concat]
    exact len

private theorem reattach_contacts {V : Type} {G : SimpleGraph V} {x y a b : V}
    {p : G.Walk x y} {k : ℕ} {C T : Finset V} (disj : Disjoint C T)
    (ha : a ∈ T) (hb : b ∈ T) (ne : a ≠ b) (ax : G.Adj a x) (by' : G.Adj b y)
    (hp : p.IsPath) (len : p.length + 2 = 2^k)
    (inside : ∀ z ∈ p.support, z ∈ C) :
    ∃ q : G.Walk a b, q.IsPath ∧ q.length = 2^k ∧
      ∀ z ∈ q.support, z = a ∨ z = b ∨ z ∈ C := by
  have aa : a ∉ p.support := fun h => disjoint_left.mp disj (inside a h) ha
  have bb : b ∉ p.support := fun h => disjoint_left.mp disj (inside b h) hb
  refine ⟨.cons ax (p.concat by'.symm), ?_, ?_, ?_⟩
  · apply (hp.concat bb _).cons
    simp [aa, ne]
  · rw [Walk.length_cons, Walk.length_concat]
    exact len
  · intro z hz
    rw [Walk.support_cons, List.mem_cons, Walk.support_concat, List.mem_append,
      List.mem_singleton] at hz
    exact hz.imp_right fun h => h.elim (fun e => .inr (inside _ e)) Or.inl

/-- Under one-deficit minimality, a region with at least three contact
edges and at most one unit of internal degree shortfall after counting
these edges admits an actual power-length path between distinct contacts.
The path is supported in the region except at its ends. The exponent
one allows two edges meeting at a common vertex of the region. -/
theorem collapse_contacts {V : Type} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) [DecidableRel G.Adj] (C T : Finset V)
    (free : ¬ HasDyadicCycle G) (small : OneDeficitBound (Fintype.card V))
    (disj : Disjoint C T) (outside : C.card + 2 ≤ Fintype.card V)
    (edges : 3 ≤ ∑ x : C, (T.filter fun t => G.Adj x.val t).card)
    (budget : (∑ x : C, (3 - ((G.induce (↑C : Set V)).degree x +
      (T.filter fun t => G.Adj x.val t).card))) ≤ 1) :
    ∃ (k : ℕ) (a b : V) (p : G.Walk a b), 1 ≤ k ∧ a ∈ T ∧ b ∈ T ∧
      a ≠ b ∧ p.IsPath ∧ p.length = 2^k ∧
      ∀ z ∈ p.support, z = a ∨ z = b ∨ z ∈ C := by
  let N (x : C) := T.filter fun t => G.Adj x.val t
  by_cases repeated : ∃ x : C, 1 < (N x).card
  · obtain ⟨x, hx⟩ := repeated
    obtain ⟨a, ha, b, hb, ne⟩ := one_lt_card.mp hx
    obtain ⟨ta, xa⟩ := mem_filter.mp ha
    obtain ⟨tb, xb⟩ := mem_filter.mp hb
    obtain ⟨p, hp, lp, sp⟩ := reattach_contacts (p := .nil) (k := 1) disj
      ta tb ne xa.symm xb.symm .nil rfl (by
        intro z hz
        obtain rfl : z = x.val := by simpa using hz
        exact x.property)
    exact ⟨1, a, b, p, le_rfl, ta, tb, ne, hp, lp, sp⟩
  let H := G.induce (↑C : Set V)
  let A : Finset C := univ.filter fun x => 0 < (N x).card
  have count (x : C) : (if x ∈ A then 1 else 0) = (N x).card := by
    have h : (N x).card ≤ 1 := Nat.le_of_not_gt (fun h => repeated ⟨x, h⟩)
    simp only [A, mem_filter, mem_univ, true_and]
    split <;> omega
  have enough : 3 ≤ A.card := by
    have h : (∑ x : C, if x ∈ A then 1 else (0 : ℕ)) = A.card := by
      rw [sum_boole, Nat.cast_id, show univ.filter (fun x => x ∈ A) = A by ext; simp]
    rw [← h]
    simp_rw [count]
    exact edges
  have hb : OneDeficitBound (Fintype.card C + 2) :=
    small.mono (by simpa using outside)
  have hd : (∑ x : C, (3 - (H.degree x + if x ∈ A then 1 else 0))) + (3 - A.card) ≤ 1 := by
    rw [Nat.sub_eq_zero_of_le enough, add_zero]
    simp_rw [count]
    exact budget
  let e := Embedding.induce (G := G) (↑C : Set V)
  have hf : ¬ HasDyadicCycle H := by
    rintro ⟨k, x, p, hk, hp, lp⟩
    exact free ⟨k, _, p.map e.toHom, hk, hp.map e.injective, (Walk.length_map _ _).trans lp⟩
  obtain ⟨k, x, y, p, hk, hx, hy, _, hp, lp⟩ := contact_star_path H A hf hb hd
  obtain ⟨a, ha⟩ := card_pos.mp ((mem_filter.mp hx).2)
  obtain ⟨b, hb⟩ := card_pos.mp ((mem_filter.mp hy).2)
  obtain ⟨ta, xa⟩ := mem_filter.mp ha
  obtain ⟨tb, yb⟩ := mem_filter.mp hb
  let q : G.Walk x.val y.val := p.map e.toHom
  have hq : q.IsPath := hp.map e.injective
  have lq : q.length + 2 = 2^k := by
    rwa [show q.length = p.length from Walk.length_map e.toHom p]
  have inside (z) (hz : z ∈ q.support) : z ∈ C := by
    rw [show q.support = p.support.map e.toHom from Walk.support_map _ _, List.mem_map] at hz
    obtain ⟨w, _, rfl⟩ := hz
    exact w.property
  have ne : a ≠ b := by
    rintro rfl
    exact contact_ends_differ free hk hq lq
      (fun h => disjoint_left.mp disj (inside _ h) ta) xa.symm yb.symm
  obtain ⟨r, hr, lr, sr⟩ := reattach_contacts disj ta tb ne xa.symm yb.symm hq lq inside
  exact ⟨k, a, b, r, by omega, ta, tb, ne, hr, lr, sr⟩

end Erdos64
