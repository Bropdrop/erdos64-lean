module

public import Mathlib.Combinatorics.SimpleGraph.Finite
public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Data.Set.Card
public import Mathlib.Combinatorics.SimpleGraph.Operations
public import Mathlib.Combinatorics.SimpleGraph.Connectivity.Connected

/-! Independent statement in Mathlib. This file is never a proof input. -/

@[expose] public section
namespace Erdos64

def HasDyadicCycle {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ (k : ℕ) (x : V) (w : G.Walk x x), 2 ≤ k ∧ w.IsCycle ∧ w.length = 2^k

def CounterexampleOrderMinimal {V : Type} [Fintype V] (_G : SimpleGraph V) : Prop :=
  ∀ (U : Type) [Fintype U] [Nonempty U] (H : SimpleGraph U) [DecidableRel H.Adj],
    3 ≤ H.minDegree → ¬ HasDyadicCycle H → Fintype.card V ≤ Fintype.card U

structure TwoCut {V : Type} (G : SimpleGraph V) (b : V → Bool) (a₀ a₁ c₀ c₁ : V) : Prop where
  left : a₀ ≠ a₁
  right : c₀ ≠ c₁
  a0 : b a₀ = false
  a1 : b a₁ = false
  c0 : b c₀ = true
  c1 : b c₁ = true
  edge0 : G.Adj a₀ c₀
  edge1 : G.Adj a₁ c₁
  only : ∀ x y, G.Adj x y → b x = false → b y = true →
    (x = a₀ ∧ y = c₀) ∨ (x = a₁ ∧ y = c₁)

def shoreLengths {V : Type} (G : SimpleGraph V) (b : V → Bool) (side : Bool) (a c : V) :
    Set ℕ := {n | ∃ p : G.Walk a c, p.IsPath ∧ (∀ x ∈ p.support, b x = side) ∧ p.length = n}

def linkSums (A B : Set ℕ) : Set ℕ := {s | ∃ i ∈ A, ∃ j ∈ B, s = i + j}

def InRun (A : Set ℕ) (lo i : ℕ) : Prop := lo ≤ i ∧ ∀ t, lo ≤ t → t ≤ i → t ∈ A

theorem path_invariants {V : Type} {G : SimpleGraph V} [Fintype V] [Nonempty V]
    [DecidableRel G.Adj] (hd : 3 ≤ G.minDegree) (hf : ¬ HasDyadicCycle G)
    (hmin : CounterexampleOrderMinimal G) :
    (∀ (x y : V) (e m : ℕ), x ≠ y → 1 ≤ e → 2^e ≤ m →
      (∀ (u : V) (w : G.Walk u u), w.IsCycle → m ≤ w.length) →
      (∀ p q : G.Walk x y, p.IsPath ∧ p.length = 2^e → q.IsPath ∧ q.length = 2^e →
        p.snd = q.snd) ∨
      (∀ p q : G.Walk x y, p.IsPath ∧ p.length = 2^e → q.IsPath ∧ q.length = 2^e →
        p.penultimate = q.penultimate)) ∧
    (∀ (U T : Set V), 2 ≤ Uᶜ.ncard → T ⊆ U → 3 ≤ T.ncard →
      (∀ v ∈ T, 2 ≤ (U ∩ G.neighborSet v).ncard) →
      (∀ v ∈ U, v ∉ T → 3 ≤ (U ∩ G.neighborSet v).ncard) →
      ∃ (e : ℕ) (v w : V) (p : G.Walk v w), 2 ≤ e ∧ v ≠ w ∧ v ∈ T ∧
        w ∈ T ∧ p.IsPath ∧ p.length + 2 = 2^e ∧ ∀ u ∈ p.support, u ∈ U) ∧
    (∀ (U : Set V) (v w : V), U ≠ Set.univ → v ∈ U → w ∈ U →
      (∀ z ∈ U, 2 ≤ (U ∩ G.neighborSet z).ncard) →
      (∀ z ∈ U, z ≠ v → z ≠ w → 3 ≤ (U ∩ G.neighborSet z).ncard) →
      ¬ ∃ col : V → Bool, ∀ x ∈ U, ∀ y ∈ U, G.Adj x y → col x ≠ col y) ∧
    (∀ (side : V → Bool) (x y u v : V), TwoCut G side x y u v →
      let L := shoreLengths G side false x y
      let R := shoreLengths G side true u v
      let S := linkSums L R
      (∀ t ∈ S, ∀ e : ℕ, 2 ≤ e → t+2 ≠ 2^e) ∧
      (∃ t ∈ S, ∃ e : ℕ, 2 ≤ e ∧ t = 2^e) ∧
      (∃ t ∈ S, ∃ e : ℕ, 2 ≤ e ∧ t+1 = 2^e) ∧
      (∀ (i j : ℕ) (F : Finset (ℕ × ℕ)),
        (∀ z ∈ F, InRun L i z.1 ∧ InRun R j z.2 ∧
          ∃ e : ℕ, 2 ≤ e ∧ z.1 + z.2 = 2^e) → F.card ≤ 2)) := by
  sorry

namespace Separator

def insideDegree {V : Type} (H : SimpleGraph V) [DecidableRel H.Adj] (W : Finset V) (x : V) : ℕ :=
  (W.filter (H.Adj x)).card

def inducedDeficit {V : Type} (H : SimpleGraph V) [DecidableRel H.Adj] (W : Finset V) : ℕ :=
  ∑ x ∈ W, (3 - insideDegree H W x)

theorem complete_connected {V : Type} [Fintype V] [DecidableEq V]
    {H : SimpleGraph V} [DecidableRel H.Adj] {a b : V}
    (proper : ∀ S : Finset V, S.Nonempty → S ≠ Finset.univ → 3 ≤ inducedDeficit H S)
    (degree : ∀ u, u ≠ a → u ≠ b → 3 ≤ H.degree u) (distinct : a ≠ b)
    (order : 4 ≤ Fintype.card V) (D : Finset V) (small : D.card ≤ 2) :
    ((H ⊔ SimpleGraph.edge a b).induce {u | u ∉ D}).Connected := by
  sorry

end Separator
end Erdos64
