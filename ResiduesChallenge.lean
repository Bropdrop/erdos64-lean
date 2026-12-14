module

public import Mathlib.Data.Nat.Basic
public import Mathlib.Algebra.BigOperators.Ring.Finset

/-! Specification for a freely switchable row of arcs. The choices
outside the row are false on the left and r on the right. Index i
at an internal join denotes the pair of positions i−1 and i. -/

@[expose] public section
namespace Erdos64

def odd_join (width : ℕ) (twist left right : Bool) : ℕ :=
  if ((twist ^^ left) ^^ right) = true then width else 0

def joined_length (width : ℕ → ℕ) (twist : ℕ → Bool) (arc : ℕ → Bool → ℕ)
    (choice : ℕ → Bool) (count : ℕ) (r : Bool) : ℕ :=
  let left := fun j : ℕ => if j = 0 then false else choice (j - 1)
  (∑ j ∈ Finset.range count, (arc j (choice j) +
    odd_join (width j) (twist j) (left j) (choice j))) +
    odd_join (width count) (twist count) (left count) r

theorem odd_joins_residues
    (n m target : ℕ) (width : ℕ → ℕ) (twist : ℕ → Bool) (arc : ℕ → Bool → ℕ)
    (r : Bool) (marks : Finset ℕ)
    (hn : 0 < n) (enough : n ≤ marks.card + 1)
    (disjoint : ∀ j ∈ marks, 0 < j ∧ j < m ∧ n.Coprime (width j) ∧ j + 1 ∉ marks)
    (odd : ∀ j ≤ m, width j % 2 = 1)
    (same : ∀ j < m, arc j true % 2 = arc j false % 2)
    (parity : target % 2 = joined_length width twist arc (fun _ => false) m r % 2) :
    ∃ choice, joined_length width twist arc choice m r % (2*n) = target % (2*n) := by
  sorry

end Erdos64
