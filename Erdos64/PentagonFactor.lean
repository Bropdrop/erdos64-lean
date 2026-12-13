module

public import Erdos64.PentagonExpansion

/-!
# Ports of a spanning pentagon system

Every degree-three or higher corner has a link out of its pentagon.
In a graph without dyadic cycles the only obstruction to uniqueness
of a link is a triangle using one side of a pentagon.
-/

@[expose] public section

namespace Erdos64.PentagonSystem

open Finset

variable {V W : Type} {G : SimpleGraph V} {π : V → W} (D : PentagonSystem G π)

/-- A chord closes a four-cycle with the longer arc between its endpoints. -/
theorem internal_near (free : ¬HasDyadicCycle G) {b : W} {i j : Fin 5}
    (e : G.Adj (D.node b i) (D.node b j)) : pentagonNear i j := by
  by_contra h
  have ne : i ≠ j := fun eq => e.ne (congrArg (D.node b) eq)
  obtain ⟨p, hp, hq, hinj, adj⟩ := pentagon_arc i j ne 4
    ⟨fun hh => (h hh).elim, fun _ => .inr rfl⟩
  have edge : G.Adj (D.node b (p 0)) (D.node b (p 3)) := by
    change p 3 = j at hq
    rw [hp,hq]
    exact e
  have step (n : ℕ) (hn : n+1 < 4) := D.sides b _ _ (adj n hn)
  have eq := commonNeighbor_unique_of_no_dyadic free
    ((D.inj b).ne (show p 0 ≠ p 2 from fun he => by
      have := hinj 0 2 (by decide) (by decide) he
      omega)) (step 0 (by decide)) (step 1 (by decide)).symm edge (step 2 (by decide))
  have := hinj 1 3 (by decide) (by decide) (D.inj b eq)
  omega

/-- Two links with the same far endpoint and different near endpoints
must use two adjacent corners. -/
theorem shared_near (free : ¬HasDyadicCycle G) {b : W} {i j : Fin 5}
    {x : V} (hx : b ≠ π x) (hne : i ≠ j)
    (e : G.Adj (D.node b i) x) (e' : G.Adj (D.node b j) x) : pentagonNear i j := by
  by_contra h
  obtain ⟨p, hp, hq, _, adj⟩ := pentagon_arc i j hne 3
    ⟨fun hh => (h hh).elim, fun _ => .inl rfl⟩
  have e₁ := D.sides b _ _ (adj 0 (by decide))
  have e₂ := (D.sides b _ _ (adj 1 (by decide))).symm
  change p 2 = j at hq
  rw [hp] at e₁
  change G.Adj (D.node b (p 2)) (D.node b (p 1)) at e₂
  rw [hq] at e₂
  have eq := commonNeighbor_unique_of_no_dyadic free ((D.inj b).ne hne) e₁ e₂ e e'
  exact hx ((D.loc _ _).symm.trans (congrArg π eq))

variable [Fintype V] [DecidableRel G.Adj]

theorem external_link (cover : ∀ x, ∃ i, D.node (π x) i = x)
    (free : ¬HasDyadicCycle G) (b : W) (i : Fin 5) (high : 3 ≤ G.degree (D.node b i)) :
    ∃ c j, b ≠ c ∧ G.Adj (D.node b i) (D.node c j) := by
  classical
  by_contra no
  let left : Fin 5 := ⟨(i.val+1)%5, by omega⟩
  let right : Fin 5 := ⟨(i.val+4)%5, by omega⟩
  have sub : G.neighborFinset (D.node b i) ⊆ {D.node b left, D.node b right} := by
    intro x hx
    have e := (G.mem_neighborFinset _ _).mp hx
    obtain ⟨j,hj⟩ := cover x
    by_cases h : b = π x
    · rw [← h] at hj
      rw [← hj] at e ⊢
      have hh := D.internal_near free e
      simp only [mem_insert,mem_singleton]
      rcases hh with hh | hh
      · exact .inl (congrArg (D.node b) (Fin.ext hh.symm))
      · right
        apply congrArg (D.node b)
        apply Fin.ext
        change j.val = (i.val+4)%5
        omega
    · exact (no ⟨π x,j,h, by rw [hj]; exact e⟩).elim
  have le := (card_le_card sub).trans (card_le_two)
  rw [G.card_neighborFinset_eq_degree] at le
  omega

private theorem two_high {x y : V} (hd : degreeDeficit G ≤ 1) (h : x ≠ y) :
    3 ≤ G.degree x ∨ 3 ≤ G.degree y := by
  classical
  have hs : (∑ z ∈ ({x,y} : Finset V), (3 - G.degree z)) ≤ 1 :=
    (sum_le_sum_of_subset (subset_univ _)).trans hd
  rw [sum_insert (by simpa using h), sum_singleton] at hs
  omega

/-- All corners outside one root pentagon have external links. The root
itself has at least one. This also permits triangles in the graph. -/
theorem rooted_links [Nonempty V] (cover : ∀ x, ∃ i, D.node (π x) i = x)
    (hd : degreeDeficit G ≤ 1) (free : ¬HasDyadicCycle G) :
    ∃ r : W, (∃ w, (G.map π).Adj r w) ∧
      ∀ b, b ≠ r → ∀ i, ∃ c j, b ≠ c ∧ G.Adj (D.node b i) (D.node c j) := by
  classical
  have one : ∃ x, ∀ y, y ≠ x → 3 ≤ G.degree y := by
    by_cases low : ∃ x, ¬ 3 ≤ G.degree x
    · obtain ⟨x,hx⟩ := low
      exact ⟨x, fun _ h => (two_high hd h).resolve_right hx⟩
    · push Not at low
      exact ⟨Classical.arbitrary _, fun y _ => low y⟩
  obtain ⟨x,hx⟩ := one
  refine ⟨π x, ?_, fun b hb i => D.external_link cover free b i (hx _ ?_)⟩
  · obtain ⟨i,hi⟩ : ∃ i, 3 ≤ G.degree (D.node (π x) i) := by
      rcases two_high hd ((D.inj (π x)).ne (by decide : (0 : Fin 5) ≠ 1)) with h|h
      · exact ⟨0,h⟩
      · exact ⟨1,h⟩
    obtain ⟨c,j,ne,e⟩ := D.external_link cover free (π x) i hi
    exact ⟨c,(SimpleGraph.map_adj' π G _ _).mpr ⟨ne,_,_,e,D.loc _ _,D.loc _ _⟩⟩
  · exact fun he => hb ((D.loc _ _).symm.trans (congrArg π he))

end Erdos64.PentagonSystem
