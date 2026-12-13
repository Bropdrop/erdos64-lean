module

public import Erdos64.DetourRing

/-!
# Two replacement paths on one cycle

A replacement owns its starting vertex and all its interior vertices.
The other end belongs to the next segment. Thus marks can be consecutive
and can occur across the indexing cut in the original cycle.
-/

@[expose] public section
namespace Erdos64
open Finset

variable {V : Type}

private theorem positive_return {G : SimpleGraph V} {x y : V} (xy : G.Adj x y)
    (p : G.Walk x y) : 0 < p.length := by
  by_contra! h
  have eq := p.getVert_length
  rw [show p.length = 0 by omega, p.getVert_zero] at eq
  exact xy.ne eq

/-- Replacing two distinct edges by simple paths whose interiors
avoid the cycle and each other gives a simple cycle of the exact
combined length, with the two old edges subtracted. -/
theorem double_return (G : SimpleGraph V) (n t : ℕ) (c : ℕ → V) (hn : 3 ≤ n)
    (inj : ∀ i j, i < n → j < n → c i = c j → i = j)
    (edges : ∀ i < n, G.Adj (c i) (c ((i+1)%n)))
    (a b : ℕ) (ha : a < n) (hb : b < n) (ne : a ≠ b)
    (p : G.Walk (c a) (c ((a+1)%n))) (q : G.Walk (c b) (c ((b+1)%n)))
    (hp : p.IsPath) (hq : q.IsPath) (lengths : p.length + q.length = t+2)
    (offp : ∀ u, 0 < u → u < p.length → ∀ i < n, p.getVert u ≠ c i)
    (offq : ∀ v, 0 < v → v < q.length → ∀ i < n, q.getVert v ≠ c i)
    (avoid : ∀ u v, 0 < u → u < p.length → 0 < v → v < q.length →
      p.getVert u ≠ q.getVert v) :
    ∃ (x : V) (w : G.Walk x x), w.IsCycle ∧ w.length = n+t := by
  classical
  let owns (v : V) (i : ℕ) : Prop := (i < n ∧ v = c i) ∨
    (i = a ∧ ∃ u, 0 < u ∧ u < p.length ∧ v = p.getVert u) ∨
    (i = b ∧ ∃ u, 0 < u ∧ u < q.length ∧ v = q.getVert u)
  have unique (v : V) (i j : ℕ) (hi : owns v i) (hj : owns v j) : i = j := by
    rcases hi with ⟨hi, vi⟩ | ⟨ia, u, hu, lu, vu⟩ | ⟨ib, u, hu, lu, vu⟩ <;>
      rcases hj with ⟨hj, vj⟩ | ⟨ja, k, hk, lk, vk⟩ | ⟨jb, k, hk, lk, vk⟩
    · exact inj i j hi hj (vi.symm.trans vj)
    · exact (offp k hk lk i hi (vk.symm.trans vi)).elim
    · exact (offq k hk lk i hi (vk.symm.trans vi)).elim
    · exact (offp u hu lu j hj (vu.symm.trans vj)).elim
    · exact ia.trans ja.symm
    · exact (avoid u k hu lu hk lk (vu.symm.trans vk)).elim
    · exact (offq u hu lu j hj (vu.symm.trans vj)).elim
    · exact (avoid k u hk lk hu lu (vk.symm.trans vu)).elim
    · exact ib.trans jb.symm
  let tag := fun v => if h : ∃ i, owns v i then h.choose else 0
  have loc (v : V) (i : ℕ) (h : owns v i) : tag v = i := by
    have e : ∃ i, owns v i := ⟨i, h⟩
    rw [show tag v = e.choose from dite_eq_left e]
    exact unique v _ _ e.choose_spec h
  let D : DetourRing G n := ⟨c, tag⟩
  let weight (i : ℕ) := 1 + (if i = a then p.length - 1 else 0) +
    (if i = b then q.length - 1 else 0)
  have lp := positive_return (edges a ha) p
  have lq := positive_return (edges b hb) q
  have paths (i : ℕ) (hi : i < n) : D.arc i (weight i) := by
    by_cases ia : i = a
    · subst i
      rw [show weight a = p.length by simp [weight, ne]; omega]
      refine ⟨p, hp, rfl, lp, ?_⟩
      intro u hu
      apply loc
      by_cases h : u = 0
      · subst u
        exact .inl ⟨ha, p.getVert_zero⟩
      · exact .inr (.inl ⟨rfl, u, by omega, hu, rfl⟩)
    by_cases ib : i = b
    · subst i
      rw [show weight b = q.length by simp [weight, ne.symm]; omega]
      refine ⟨q, hq, rfl, lq, ?_⟩
      intro u hu
      apply loc
      by_cases h : u = 0
      · subst u
        exact .inl ⟨hb, q.getVert_zero⟩
      · exact .inr (.inr ⟨rfl, u, by omega, hu, rfl⟩)
    rw [show weight i = 1 by simp [weight, ia, ib]]
    have edge := edges i hi
    refine ⟨edge.toWalk, edge.isPath_toWalk, edge.length_toWalk, by decide, ?_⟩
    intro u hu
    obtain rfl : u = 0 := by omega
    exact loc _ _ (.inl ⟨hi, edge.toWalk.getVert_zero⟩)
  have total : (∑ i ∈ range n, weight i) = n+t := by
    simp [weight, sum_add_distrib, ha, hb]
    omega
  rw [← total]
  exact D.realize weight paths (by rw [total]; omega)

/-- Between consecutive vertices of a ten-cycle there is a simple
return path of the specified length, with interior in S and off
the ten-cycle. The endpoints need not belong to S. -/
def mark_return (G : SimpleGraph V) (c : ℕ → V) (i : ℕ) (S : Set V) (l : ℕ) : Prop :=
  ∃ p : G.Walk (c i) (c ((i+1)%10)), p.IsPath ∧ p.length = l ∧
    ∀ u, 0 < u → u < l → p.getVert u ∈ S ∧ ∀ j < 10, p.getVert u ≠ c j


/-- Two distinct marks on a ten-cycle both allow a return of length
14 and a return of length 10 or 12. Each mark may reuse vertices
between its own alternatives. Disjoint interior regions across the
two marks suffice for a simple cycle of length 32. -/
theorem decagon_returns (G : SimpleGraph V) (c : ℕ → V)
    (inj : ∀ i j, i < 10 → j < 10 → c i = c j → i = j)
    (edges : ∀ i < 10, G.Adj (c i) (c ((i+1)%10)))
    (a b : ℕ) (ha : a < 10) (hb : b < 10) (ne : a ≠ b)
    (S T : Set V) (disj : Disjoint S T)
    (longA : mark_return G c a S 14)
    (shortA : mark_return G c a S 10 ∨ mark_return G c a S 12)
    (longB : mark_return G c b T 14)
    (shortB : mark_return G c b T 10 ∨ mark_return G c b T 12) :
    ∃ (x : V) (w : G.Walk x x), w.IsCycle ∧ w.length = 32 := by
  have pair : ∃ r s, mark_return G c a S r ∧ mark_return G c b T s ∧ r+s = 24 := by
    rcases shortA with ten | twelve
    · exact ⟨10, 14, ten, longB, rfl⟩
    rcases shortB with ten' | twelve'
    · exact ⟨14, 10, longA, ten', rfl⟩
    · exact ⟨12, 12, twelve, twelve', rfl⟩
  obtain ⟨_, _, ⟨p, hp, rfl, fp⟩, ⟨q, hq, rfl, fq⟩, lengths⟩ := pair
  apply double_return G 10 22 c (by decide) inj edges a b ha hb ne p q hp hq lengths
  · exact fun u h l => (fp u h l).2
  · exact fun u h l => (fq u h l).2
  · intro u v hu lu hv lv he
    exact Set.disjoint_left.mp disj (fp u hu lu).1 (he.symm ▸ (fq v hv lv).1)

end Erdos64
