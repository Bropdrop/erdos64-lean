module

public import Mathlib.Data.Nat.Basic

/-! Independent arithmetic specification for switches on four and eight ten-cycles.
A true input type means the short length is one, false means three.
A true switch takes the short path, false takes the long path. -/

@[expose] public section
namespace Erdos64

def decagon_arc (d x : Bool) : ℕ :=
  if x then (if d then 1 else 3) else 8 - (if d then 1 else 3)

theorem decagon_four
    (d₁ d₂ d₃ d₄ b₀ b₁ b₂ b₃ b₄ : Bool) (r : ℕ)
    (parity : r % 2 = (b₀.toNat + b₁.toNat + b₂.toNat + b₃.toNat + b₄.toNat) % 2) :
    ∃ x₁ x₂ x₃ x₄ : Bool,
      (decagon_arc d₁ x₁ + decagon_arc d₂ x₂ + decagon_arc d₃ x₃ + decagon_arc d₄ x₄ +
        (b₀ ^^ x₁).toNat + (b₁ ^^ x₁ ^^ x₂).toNat + (b₂ ^^ x₂ ^^ x₃).toNat +
        (b₃ ^^ x₃ ^^ x₄).toNat + (b₄ ^^ x₄).toNat) % 8 = r % 8 := by
  sorry

theorem decagon_eight
    (d₁ d₂ d₃ d₄ d₅ d₆ d₇ d₈ b₀ b₁ b₂ b₃ b₄ b₅ b₆ b₇ b₈ : Bool) (r : ℕ)
    (parity : r % 2 = (b₀.toNat + b₁.toNat + b₂.toNat + b₃.toNat + b₄.toNat +
      b₅.toNat + b₆.toNat + b₇.toNat + b₈.toNat) % 2) :
    ∃ x₁ x₂ x₃ x₄ x₅ x₆ x₇ x₈ : Bool,
      (decagon_arc d₁ x₁ + decagon_arc d₂ x₂ + decagon_arc d₃ x₃ + decagon_arc d₄ x₄ +
        decagon_arc d₅ x₅ + decagon_arc d₆ x₆ + decagon_arc d₇ x₇ + decagon_arc d₈ x₈ +
        (b₀ ^^ x₁).toNat + (b₁ ^^ x₁ ^^ x₂).toNat + (b₂ ^^ x₂ ^^ x₃).toNat +
        (b₃ ^^ x₃ ^^ x₄).toNat + (b₄ ^^ x₄ ^^ x₅).toNat + (b₅ ^^ x₅ ^^ x₆).toNat +
        (b₆ ^^ x₆ ^^ x₇).toNat + (b₇ ^^ x₇ ^^ x₈).toNat + (b₈ ^^ x₈).toNat) % 8 = r % 8 ∧
      12 ≤ (decagon_arc d₁ x₁ - 1)/2 + (decagon_arc d₂ x₂ - 1)/2 +
        (decagon_arc d₃ x₃ - 1)/2 + (decagon_arc d₄ x₄ - 1)/2 +
        (decagon_arc d₅ x₅ - 1)/2 + (decagon_arc d₆ x₆ - 1)/2 +
        (decagon_arc d₇ x₇ - 1)/2 + (decagon_arc d₈ x₈ - 1)/2 ∧
      ((x₁ = false ∧ x₂ = false ∧ x₃ = false ∧ x₄ = false) ∨
        (x₅ = false ∧ x₆ = false ∧ x₇ = false ∧ x₈ = false)) := by
  sorry

end Erdos64
