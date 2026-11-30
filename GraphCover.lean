module

public import Mathlib.Combinatorics.SimpleGraph.Finite
public import Mathlib.Tactic

@[expose] public section

/-!+# Arbitrary permutation covers and path lifting

The transport of each oriented edge is an arbitrary permutation.  The only
compatibility is reversal of orientation.  In particular no commutativity,
transitivity, connectedness, or regularity of the permutation action is used.
-/

namespace Erdos64

universe u v

structure PermutationCover {V : Type u} (B : SimpleGraph V) (S : Type v) where
  transport : V → V → Equiv.Perm S
  reverse : ∀ a b, transport b a = (transport a b).symm

namespace PermutationCover

variable {V : Type u} {S : Type v} {B : SimpleGraph V}

def graph (C : PermutationCover B S) : SimpleGraph (V × S) where
  Adj x y := B.Adj x.1 y.1 ∧ C.transport x.1 y.1 x.2 = y.2
  symm := ⟨by
    intro x y h
    refine ⟨h.1.symm, ?_⟩
    rw [C.reverse, ← h.2]
    exact Equiv.symm_apply_apply _ _⟩
  loopless := ⟨by
    intro x h
    exact B.irrefl h.1⟩

instance graphDecidableAdj [DecidableEq S] [DecidableRel B.Adj]
    (C : PermutationCover B S) : DecidableRel C.graph.Adj := fun _ _ =>
  inferInstanceAs (Decidable (_ ∧ _))

/-- The composed bijection along a specified sequence of base vertices. -/
def along (C : PermutationCover B S) (p : Nat → V) : Nat → Equiv.Perm S
  | 0 => Equiv.refl S
  | n + 1 => (C.along p n).trans (C.transport (p n) (p (n + 1)))

@[simp] theorem along_zero (C : PermutationCover B S) (p : Nat → V) :
    C.along p 0 = Equiv.refl S := rfl

@[simp] theorem along_succ_apply (C : PermutationCover B S) (p : Nat → V)
    (n : Nat) (s : S) :
    C.along p (n + 1) s = C.transport (p n) (p (n + 1)) (C.along p n s) := rfl

/-- The lift beginning on the sheet `s`; every prefix is a bijection of sheets. -/
def liftPath (C : PermutationCover B S) (p : Nat → V) (s : S) (j : Nat) : V × S :=
  (p j, C.along p j s)

@[simp] theorem liftPath_fst (C : PermutationCover B S) (p : Nat → V)
    (s : S) (j : Nat) : (C.liftPath p s j).1 = p j := rfl

@[simp] theorem liftPath_snd (C : PermutationCover B S) (p : Nat → V)
    (s : S) (j : Nat) : (C.liftPath p s j).2 = C.along p j s := rfl

@[simp] theorem liftPath_zero (C : PermutationCover B S) (p : Nat → V) (s : S) :
    C.liftPath p s 0 = (p 0, s) := rfl

theorem liftPath_adj (C : PermutationCover B S) (p : Nat → V) (s : S) (j : Nat)
    (h : B.Adj (p j) (p (j + 1))) :
    C.graph.Adj (C.liftPath p s j) (C.liftPath p s (j + 1)) := ⟨h, rfl⟩

theorem liftPath_injective_of_base (C : PermutationCover B S) (p : Nat → V)
    (s : S) {j k : Nat} (h : p j = p k → j = k)
    (heq : C.liftPath p s j = C.liftPath p s k) : j = k :=
  h (congrArg Prod.fst heq)

theorem liftPath_sheet_injective (C : PermutationCover B S) (p : Nat → V)
    (j : Nat) {s t : S}
    (h : C.liftPath p s j = C.liftPath p t j) : s = t :=
  (C.along p j).injective (congrArg Prod.snd h)

end PermutationCover

end Erdos64
