module

public import Erdos64.TerminalOpening
public import Mathlib.Data.Fintype.BigOperators

/-!
# A path forced by one fresh contact vertex

Join a new vertex to exactly the chosen contacts. A small enough total
degree deficit forces a dyadic cycle in this extension by the one-deficit
bound. Opening it at the fresh vertex gives a path in the original graph.
-/

@[expose] public section

namespace Erdos64

open SimpleGraph

namespace ContactStar

variable {V : Type} (H : SimpleGraph V) (A : Finset V)

/-- Adjoin one fresh vertex adjacent to exactly the elements of A. -/
def extension : SimpleGraph (Option V) where
  Adj
    | none, none => False
    | none, some x => x ∈ A
    | some x, none => x ∈ A
    | some x, some y => H.Adj x y
  symm := ⟨by
    intro x y h
    cases x <;> cases y
    · exact h
    · exact h
    · exact h
    · exact SimpleGraph.Adj.symm (G := H) h⟩
  loopless := ⟨by
    intro x h
    cases x with
    | none => exact h
    | some x => exact H.loopless.irrefl x h⟩

private def dropRoot : {x : Option V // x ≠ none} → V
  | ⟨some x, _⟩ => x
  | ⟨none, h⟩ => (h rfl).elim

private theorem some_dropRoot (x : {x : Option V // x ≠ none}) :
    some (dropRoot x) = x.val := by
  rcases x with ⟨_ | x, h⟩
  · exact (h rfl).elim
  · rfl

private def forget : (extension H A).induce {v | v ≠ none} →g H where
  toFun := dropRoot
  map_rel' := by
    intro x y h
    change (extension H A).Adj x.val y.val at h
    rw [← some_dropRoot x, ← some_dropRoot y] at h
    exact h

private theorem forget_injective : Function.Injective (forget H A) := by
  intro x y h
  apply Subtype.ext
  rw [← some_dropRoot x, ← some_dropRoot y]
  exact congrArg some h

private theorem contact {x : {x : Option V // x ≠ none}}
    (h : (extension H A).Adj none x.val) : forget H A x ∈ A := by
  rw [← some_dropRoot x] at h
  exact h

/-- A dyadic cycle using the fresh vertex opens to a path between
its contacts, returned as a walk in the original graph. -/
theorem open_extension (hf : ¬ HasDyadicCycle H) (hB : HasDyadicCycle (extension H A)) :
    ∃ (k : ℕ) (x y : V) (p : H.Walk x y),
      2 ≤ k ∧ x ∈ A ∧ y ∈ A ∧ x ≠ y ∧ p.IsPath ∧ p.length + 2 = 2^k := by
  have hi := forget_injective H A
  have hfree : ¬ HasDyadicCycle ((extension H A).induce {v | v ≠ none}) := by
    rintro ⟨k, x, p, hk, hp, hl⟩
    exact hf ⟨k, _, p.map (forget H A), hk, hp.map hi, (Walk.length_map _ _).trans hl⟩
  obtain ⟨k, x, y, p, hk, hx, hy, hxy, hp, hl⟩ := terminal_opening none hB hfree
  refine ⟨k, _, _, p.map (forget H A), hk, contact H A hx, contact H A hy,
    hi.ne hxy, hp.map hi, ?_⟩
  rwa [Walk.length_map]

variable [Fintype V] [DecidableEq V]

/-- The degree of the new vertex counts the contacts. -/
theorem degree_root [DecidableRel (extension H A).Adj] :
    (extension H A).degree none = A.card := by
  have h : (extension H A).neighborFinset none = A.image some := by
    ext x
    rw [mem_neighborFinset]
    cases x <;> simp [extension]
  rw [← card_neighborFinset_eq_degree, h, Finset.card_image_of_injective _ (Option.some_injective V)]

variable [DecidableRel H.Adj]

/-- Exactly the contacts gain one edge. -/
theorem degree_old [DecidableRel (extension H A).Adj] (x : V) :
    (extension H A).degree (some x) = H.degree x + if x ∈ A then 1 else 0 := by
  let S := (H.neighborFinset x).image some
  have h : (extension H A).neighborFinset (some x) =
      if x ∈ A then insert none S else S := by
    ext y
    rw [mem_neighborFinset]
    cases y <;> by_cases hx : x ∈ A <;> simp [S, hx, mem_neighborFinset, extension]
  have hn : none ∉ S := by simp [S]
  have hc : S.card = H.degree x :=
    (Finset.card_image_of_injective _ (Option.some_injective V)).trans
      (H.card_neighborFinset_eq_degree x)
  rw [← card_neighborFinset_eq_degree, h]
  split <;> simp [hn, hc]

/-- Exact total degree deficit after adding one new vertex. -/
theorem deficit [DecidableRel (extension H A).Adj] :
    degreeDeficit (extension H A) =
      (∑ x : V, (3 - (H.degree x + if x ∈ A then 1 else 0))) + (3 - A.card) := by
  rw [degreeDeficit, Fintype.sum_option, degree_root, add_comm]
  simp_rw [degree_old]

end ContactStar

open ContactStar

/-- If attaching one new vertex to the chosen contacts leaves at most
one unit of deficit, minimality forces a simple path between two distinct
chosen contacts whose length plus two is a power of two. -/
theorem contact_star_path {V : Type} [Fintype V] [DecidableEq V]
    (H : SimpleGraph V) [DecidableRel H.Adj] (A : Finset V)
    (hf : ¬ HasDyadicCycle H) (hb : OneDeficitBound (Fintype.card V + 2))
    (hd : (∑ x : V, (3 - (H.degree x + if x ∈ A then 1 else 0))) + (3 - A.card) ≤ 1) :
    ∃ (k : ℕ) (x y : V) (p : H.Walk x y),
      2 ≤ k ∧ x ∈ A ∧ y ∈ A ∧ x ≠ y ∧ p.IsPath ∧ p.length + 2 = 2^k := by
  classical
  have hB : HasDyadicCycle (extension H A) := by
    apply hb (Option V)
    · rw [Fintype.card_option]
      omega
    · rwa [deficit]
  exact open_extension H A hf hB

end Erdos64
