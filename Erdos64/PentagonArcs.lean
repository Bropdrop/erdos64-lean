module

public import Erdos64.VariableRing

/-!
# The two simple routes between distinct corners of a pentagon

Weights count vertices, including both endpoints. The two possibilities
are 2 and 5 at adjacent corners, or 3 and 4 at nonadjacent corners.
-/

@[expose] public section

namespace Erdos64

def pentagonNear (a b : Fin 5) : Prop :=
  (a.val + 1) % 5 = b.val ∨ (b.val + 1) % 5 = a.val

def pentagonWeight (a b : Fin 5) (w : ℕ) : Prop :=
  (pentagonNear a b → w = 2 ∨ w = 5) ∧ (¬pentagonNear a b → w = 3 ∨ w = 4)

/-- Take the specified number of vertices consecutively in the direction
that reaches the required endpoint. No corner can occur twice. -/
theorem pentagon_arc (a b : Fin 5) (hne : a ≠ b) (w : ℕ) (hw : pentagonWeight a b w) :
    ∃ p : ℕ → Fin 5, p 0 = a ∧ p (w-1) = b ∧
      (∀ j k, j < w → k < w → p j = p k → j = k) ∧
      ∀ j, j+1 < w → pentagonNear (p j) (p (j+1)) := by
  have hlen : w ≤ 5 := by
    by_cases h : pentagonNear a b
    · rcases hw.1 h with rfl | rfl <;> decide
    · rcases hw.2 h with rfl | rfl <;> decide
  have endpoint : (a.val + (w-1)) % 5 = b.val ∨ (a.val + 5 - (w-1)) % 5 = b.val := by
    have hval : a.val ≠ b.val := fun h => hne (Fin.ext h)
    by_cases h : pentagonNear a b
    · have := hw.1 h
      unfold pentagonNear at h
      omega
    · have := hw.2 h
      unfold pentagonNear at h
      omega
  rcases endpoint with h | h
  · let p : ℕ → Fin 5 := fun i => ⟨(a.val + i) % 5, by omega⟩
    refine ⟨p, Fin.ext ?_, Fin.ext h, ?_, ?_⟩
    · change (a.val + 0) % 5 = a.val
      omega
    · intro j k hj hk he
      have : (a.val + j) % 5 = (a.val + k) % 5 := congrArg Fin.val he
      omega
    · intro j _
      left
      change ((a.val + j) % 5 + 1) % 5 = (a.val + (j+1)) % 5
      omega
  · let p : ℕ → Fin 5 := fun i => ⟨(a.val + 5 - i) % 5, by omega⟩
    refine ⟨p, Fin.ext ?_, Fin.ext h, ?_, ?_⟩
    · change (a.val + 5 - 0) % 5 = a.val
      omega
    · intro j k hj hk he
      have : (a.val + 5 - j) % 5 = (a.val + 5 - k) % 5 := congrArg Fin.val he
      omega
    · intro j hj
      right
      change ((a.val + 5 - (j+1)) % 5 + 1) % 5 = (a.val + 5 - j) % 5
      omega

end Erdos64
