module

public import Erdos64.TerminalCut

/-!
# The simple graph of selected length-two paths

For each intermediate vertex select zero or two neighbors on the
other side. Distinct intermediate vertices contributing at one endpoint
give distinct other endpoints, since a repeated pair would close a square.
-/

@[expose] public section

namespace Erdos64

/-- Replacing the selected paths by edges preserves the incidence lower
bounds on degrees, and hence the bound on total degree deficit. -/
theorem parity_degree {V X Y : Type} [Fintype X] [Fintype Y] [DecidableEq X]
    (G : SimpleGraph V) (free : ¬ HasDyadicCycle G)
    (a : X → V) (b : Y → V) (ha : Function.Injective a) (hb : Function.Injective b)
    (T : Y → Finset X) (pairs : ∀ y, (T y).card = 0 ∨ (T y).card = 2)
    (edges : ∀ y x, x ∈ T y → G.Adj (a x) (b y))
    (bound : (∑ x : X, (3 - ((Finset.univ : Finset Y).filter (fun y => x ∈ T y)).card)) ≤ 1) :
    ∃ Q : SimpleGraph X, ∃ inst : DecidableRel Q.Adj, @degreeDeficit X _ Q inst ≤ 1 ∧
      ∀ x x', Q.Adj x x' → ∃ y, x ∈ T y ∧ x' ∈ T y := by
  classical
  let Q : SimpleGraph X := {
    Adj x x' := x ≠ x' ∧ ∃ y, x ∈ T y ∧ x' ∈ T y
    symm := ⟨by
      rintro x x' ⟨hne, y, hx, hx'⟩
      exact ⟨hne.symm, y, hx', hx⟩⟩
    loopless := ⟨fun _ h => h.1 rfl⟩
  }
  refine ⟨Q, inferInstance, ?_, fun _ _ h => h.2⟩
  unfold degreeDeficit
  refine le_trans (Finset.sum_le_sum ?_) bound
  intro x _
  apply Nat.sub_le_sub_left
  rw [← Q.card_neighborFinset_eq_degree]
  have other (y : Y) : ∃ z : X, x ∈ T y → z ∈ T y ∧ z ≠ x := by
    by_cases h : x ∈ T y
    · have hp := Finset.card_pos.mpr ⟨x, h⟩
      have ht := pairs y
      obtain ⟨z, hz⟩ := Finset.exists_mem_ne (show 1 < (T y).card by omega) x
      exact ⟨z, fun _ => hz⟩
    · exact ⟨x, fun h' => (h h').elim⟩
  choose f hf using other
  apply Finset.card_le_card_of_injOn f
  · intro y hy
    have hx := (Finset.mem_filter.mp hy).2
    exact (Q.mem_neighborFinset _ _).mpr ⟨(hf y hx).2.symm, y, hx, (hf y hx).1⟩
  · intro y hy z hz he
    have hx := (Finset.mem_filter.mp hy).2
    have hx' := (Finset.mem_filter.mp hz).2
    have hfy : f y ∈ T z := he.symm ▸ (hf z hx').1
    exact hb (commonNeighbor_unique_of_no_dyadic free (ha.ne (hf y hx).2.symm)
      (edges y x hx) (edges y _ (hf y hx).1) (edges z x hx') (edges z _ hfy))

end Erdos64
