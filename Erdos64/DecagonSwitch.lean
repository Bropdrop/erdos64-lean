module

public import Mathlib.Data.Nat.Basic

/-!
# Choosing arcs on a block of ten-cycles

The four-face residue calculation needs only 512 input patterns.
For eight faces we choose the half with the smaller number of
length-one options as the active block. Taking long paths in
the other half offsets all potential losses of internal shared
edges in the active half.
-/

@[expose] public section
namespace Erdos64

/-- A true type bit gives lengths one and seven, and a false type
bit gives lengths three and five. A true switch takes the short arc. -/
def decagon_arc (d x : Bool) : ℕ :=
  let short := if d then 1 else 3
  if x then short else 8 - short

/-- Enumerate the four types, five junctions and possible residues
by ordinary kernel reduction. The two exterior choices are fixed
and absorbed into the boundary junctions. -/
private theorem four_table :
    ∀ d₁ d₂ d₃ d₄ b₀ b₁ b₂ b₃ b₄ : Bool, ∀ t : Fin 8,
    t.val % 2 = (b₀.toNat + b₁.toNat + b₂.toNat + b₃.toNat + b₄.toNat) % 2 →
    ∃ x₁ x₂ x₃ x₄ : Bool,
      (decagon_arc d₁ x₁ + decagon_arc d₂ x₂ + decagon_arc d₃ x₃ + decagon_arc d₄ x₄ +
        (b₀ ^^ x₁).toNat + (b₁ ^^ x₁ ^^ x₂).toNat + (b₂ ^^ x₂ ^^ x₃).toNat +
        (b₃ ^^ x₃ ^^ x₄).toNat + (b₄ ^^ x₄).toNat) % 8 = t.val := by
  decide +kernel

/-- All residues of the compatible parity occur. -/
theorem decagon_four
    (d₁ d₂ d₃ d₄ b₀ b₁ b₂ b₃ b₄ : Bool) (t : ℕ)
    (parity : t % 2 = (b₀.toNat + b₁.toNat + b₂.toNat + b₃.toNat + b₄.toNat) % 2) :
    ∃ x₁ x₂ x₃ x₄ : Bool,
      (decagon_arc d₁ x₁ + decagon_arc d₂ x₂ + decagon_arc d₃ x₃ + decagon_arc d₄ x₄ +
        (b₀ ^^ x₁).toNat + (b₁ ^^ x₁ ^^ x₂).toNat + (b₂ ^^ x₂ ^^ x₃).toNat +
        (b₃ ^^ x₃ ^^ x₄).toNat + (b₄ ^^ x₄).toNat) % 8 = t % 8 := by
  refine four_table d₁ d₂ d₃ d₄ b₀ b₁ b₂ b₃ b₄ ⟨t % 8, Nat.mod_lt _ (by decide)⟩ ?_
  change t % 8 % 2 = _
  omega

private theorem long_odd (d : Bool) : decagon_arc d false % 2 = 1 := by
  cases d <;> decide

private theorem fixed_supply (d : Bool) : (decagon_arc d false - 1)/2 = 2 + d.toNat := by
  cases d <;> decide

private theorem free_supply (d x : Bool) : 1 ≤ (decagon_arc d x - 1)/2 + d.toNat := by
  cases d <;> cases x <;> decide

/-- Four switches in one half suffice for any target of the right
parity, while retaining at least twelve internal shared edges. -/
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
  by_cases h : d₁.toNat + d₂.toNat + d₃.toNat + d₄.toNat ≤
      d₅.toNat + d₆.toNat + d₇.toNat + d₈.toNat
  · -- Freeze the second half. Junction four belongs to the active block.
    let w := decagon_arc d₅ false + decagon_arc d₆ false + decagon_arc d₇ false +
      decagon_arc d₈ false + b₅.toNat + b₆.toNat + b₇.toNat + b₈.toNat
    have par : (r%8 + 8 - w%8) % 2 =
        (b₀.toNat + b₁.toNat + b₂.toNat + b₃.toNat + b₄.toNat) % 2 := by
      have := long_odd d₅
      have := long_odd d₆
      have := long_odd d₇
      have := long_odd d₈
      dsimp only [w]
      omega
    obtain ⟨a,b,c,d,res⟩ := decagon_four d₁ d₂ d₃ d₄ b₀ b₁ b₂ b₃ b₄ _ par
    refine ⟨a,b,c,d,false,false,false,false,?_,?_,.inr ⟨rfl,rfl,rfl,rfl⟩⟩
    · simp only [Bool.xor_false]
      dsimp only [w] at res
      omega
    · rw [fixed_supply, fixed_supply, fixed_supply, fixed_supply]
      have := free_supply d₁ a
      have := free_supply d₂ b
      have := free_supply d₃ c
      have := free_supply d₄ d
      omega
  · -- Freeze the first half instead. The same middle junction now
    -- acts as the initial boundary of the second half.
    let w := decagon_arc d₁ false + decagon_arc d₂ false + decagon_arc d₃ false +
      decagon_arc d₄ false + b₀.toNat + b₁.toNat + b₂.toNat + b₃.toNat
    have par : (r%8 + 8 - w%8) % 2 =
        (b₄.toNat + b₅.toNat + b₆.toNat + b₇.toNat + b₈.toNat) % 2 := by
      have := long_odd d₁
      have := long_odd d₂
      have := long_odd d₃
      have := long_odd d₄
      dsimp only [w]
      omega
    obtain ⟨a,b,c,d,res⟩ := decagon_four d₅ d₆ d₇ d₈ b₄ b₅ b₆ b₇ b₈ _ par
    refine ⟨false,false,false,false,a,b,c,d,?_,?_,.inl ⟨rfl,rfl,rfl,rfl⟩⟩
    · simp only [Bool.xor_false]
      dsimp only [w] at res
      omega
    · rw [fixed_supply, fixed_supply, fixed_supply, fixed_supply]
      have := free_supply d₅ a
      have := free_supply d₆ b
      have := free_supply d₇ c
      have := free_supply d₈ d
      omega

end Erdos64
