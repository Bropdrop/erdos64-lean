module

public import Erdos64.ParitySelection
public import Erdos64.ParityTrim
public import Erdos64.ParityDegree
public import Erdos64.ParityLift
public import Erdos64.TerminalOpening

/-!
# A smaller graph forced by a rectangular incidence pattern

Each candidate branch has three selected links. At the intermediate
vertices at most three links are available. A binary selection leaves
just one possible odd row. Trimming that incidence suffices to construct
a smaller simple graph of total deficit at most one.
-/

@[expose] public section
namespace Erdos64
open Finset

variable {V X Y : Type} [Fintype V] [Fintype X] [Fintype Y]
  [Nonempty X] [Nonempty Y] [DecidableEq X]

/-- The two vertex lists need not cover the host. Additional edges and
arbitrary degrees are allowed. The comparison is with all smaller graphs
of total deficit at most one, including nonbipartite ones. -/
theorem parity_reduction (G : SimpleGraph V) (a : X → V) (b : Y → V)
    (ha : Function.Injective a) (hb : Function.Injective b) (sep : ∀ x y, a x ≠ b y)
    (R : Y → Finset X) (edges : ∀ y x, x ∈ R y → G.Adj (a x) (b y))
    (col : ∀ x, ((univ : Finset Y).filter (fun y => x ∈ R y)).card = 3)
    (cap : ∀ y, (R y).card ≤ 3) (size : Fintype.card Y ≤ Fintype.card X + 1)
    (small : OneDeficitBound (Fintype.card V)) : HasDyadicCycle G := by
  classical
  by_contra free
  obtain ⟨S,ne,z,even⟩ := parity_selection R col size
  obtain ⟨T,sub,pairs,bound⟩ := parity_trim R col cap S z even
  let : Nonempty ↥S := ne.to_subtype
  let U := fun y => (T y).subtype (· ∈ S)
  let a' : ↥S → V := fun x => a x.val
  have ha' : Function.Injective a' := ha.comp Subtype.val_injective
  have hpair (y : Y) : (U y).card = 0 ∨ (U y).card = 2 := by
    have h : ∀ x ∈ T y, x ∈ S := fun _ hx => (mem_inter.mp (sub y hx)).2
    simpa only [U, card_subtype, filter_eq_self.mpr h] using pairs y
  have he (y : Y) (x : ↥S) (hx : x ∈ U y) : G.Adj (a' x) (b y) :=
    edges y _ (mem_inter.mp (sub y (mem_subtype.mp hx))).1
  have hsum : (∑ x : ↥S, (3 - ((univ : Finset Y).filter (fun y => x ∈ U y)).card)) ≤ 1 := by
    rw [← sum_attach] at bound
    simpa only [U,mem_subtype,attach_eq_univ] using bound
  obtain ⟨Q,inst,deficit,repr⟩ := parity_degree G free a' b ha' hb U hpair he hsum
  let : DecidableRel Q.Adj := inst
  have lt : Fintype.card ↥S < Fintype.card V := by
    refine Fintype.card_lt_of_injective_not_surjective a' ha' ?_
    intro surj
    obtain ⟨x,hx⟩ := surj (b z)
    exact sep x.val z hx
  exact free (parity_lift G Q a' b ha' hb (fun x y => sep x.val y)
    U hpair he repr (small _ Q lt deficit))

/-- If deleting the root avoids all dyadic cycles, parity forces the
missing simple path between two distinct neighbors of the root. -/
theorem parity_terminal_path (G : SimpleGraph V) (a : X → V) (b : Y → V)
    (ha : Function.Injective a) (hb : Function.Injective b) (sep : ∀ x y, a x ≠ b y)
    (R : Y → Finset X) (edges : ∀ y x, x ∈ R y → G.Adj (a x) (b y))
    (col : ∀ x, ((univ : Finset Y).filter (fun y => x ∈ R y)).card = 3)
    (cap : ∀ y, (R y).card ≤ 3) (size : Fintype.card Y ≤ Fintype.card X + 1)
    (small : OneDeficitBound (Fintype.card V))
    (r : V) (free : ¬ HasDyadicCycle (G.induce {v | v ≠ r})) :
    ∃ (k : ℕ) (x y : {v : V // v ≠ r}) (p : (G.induce {v | v ≠ r}).Walk x y),
      2 ≤ k ∧ G.Adj r x.val ∧ G.Adj r y.val ∧ x ≠ y ∧ p.IsPath ∧ p.length + 2 = 2^k :=
  terminal_opening r (parity_reduction G a b ha hb sep R edges col cap size small) free

end Erdos64
