module

public import Mathlib.Data.Nat.Basic

/-!
Independent specification of arc selection along six consecutive faces.
There are seven shared paths, including the two boundary paths. The
bits at the boundary encode the chosen arcs on the neighboring faces.
-/

@[expose] public section
namespace Erdos64

def odd_join (width : ℕ) (twist left right : Bool) : ℕ :=
  if ((twist ^^ left) ^^ right) = true then width else 0

theorem odd_joins_six
    (w₀ w₁ w₂ w₃ w₄ w₅ w₆ : ℕ) (b₀ b₁ b₂ b₃ b₄ b₅ b₆ : Bool)
    (p q r s u v : Bool → ℕ) (target : ℕ)
    (h₀ : w₀ % 2 = 1) (h₁ : w₁ % 2 = 1) (h₂ : w₂ % 2 = 1)
    (h₃ : w₃ % 2 = 1) (h₄ : w₄ % 2 = 1) (h₅ : w₅ % 2 = 1) (h₆ : w₆ % 2 = 1)
    (hp : p true % 2 = p false % 2) (hq : q true % 2 = q false % 2)
    (hr : r true % 2 = r false % 2) (hs : s true % 2 = s false % 2)
    (hu : u true % 2 = u false % 2) (hv : v true % 2 = v false % 2)
    (ht : target % 2 = (p false + q false + r false + s false + u false + v false +
      b₀.toNat + b₁.toNat + b₂.toNat + b₃.toNat + b₄.toNat + b₅.toNat + b₆.toNat) % 2) :
    ∃ a b c d e f : Bool,
      (p a + q b + r c + s d + u e + v f +
        odd_join w₀ b₀ false a + odd_join w₁ b₁ a b + odd_join w₂ b₂ b c +
        odd_join w₃ b₃ c d + odd_join w₄ b₄ d e + odd_join w₅ b₅ e f +
        odd_join w₆ b₆ f false) % 8 = target % 8 := by
  sorry

end Erdos64
