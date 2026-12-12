module

public import Erdos64.PathTurns
public import Erdos64.RunBound
public import Erdos64.TerminalEdge

@[expose] public section

namespace Erdos64

/-- All sizes of matching witnesses at a two-edge cut are constrained
by the *same* two sets of internal path lengths. No upper degree bound. -/
theorem path_invariants {V : Type} {G : SimpleGraph V} [Fintype V] [Nonempty V]
    [DecidableRel G.Adj] (hd : 3 ≤ G.minDegree) (hf : ¬ HasDyadicCycle G)
    (hmin : CounterexampleOrderMinimal G) :
    (∀ (a b : V) (k g : ℕ), a ≠ b → 1 ≤ k → 2^k ≤ g →
      (∀ (v : V) (c : G.Walk v v), c.IsCycle → g ≤ c.length) →
      (∀ p q : G.Walk a b, p.IsPath ∧ p.length = 2^k → q.IsPath ∧ q.length = 2^k →
        p.snd = q.snd) ∨
      (∀ p q : G.Walk a b, p.IsPath ∧ p.length = 2^k → q.IsPath ∧ q.length = 2^k →
        p.penultimate = q.penultimate)) ∧
    (∀ (S A : Set V), 2 ≤ Sᶜ.ncard → A ⊆ S → 3 ≤ A.ncard →
      (∀ x ∈ A, 2 ≤ (S ∩ G.neighborSet x).ncard) →
      (∀ x ∈ S, x ∉ A → 3 ≤ (S ∩ G.neighborSet x).ncard) →
      ∃ (k : ℕ) (x y : V) (p : G.Walk x y), 2 ≤ k ∧ x ≠ y ∧ x ∈ A ∧
        y ∈ A ∧ p.IsPath ∧ p.length + 2 = 2^k ∧ ∀ z ∈ p.support, z ∈ S) ∧
    (∀ (S : Set V) (a b : V), S ≠ Set.univ → a ∈ S → b ∈ S →
      (∀ x ∈ S, 2 ≤ (S ∩ G.neighborSet x).ncard) →
      (∀ x ∈ S, x ≠ a → x ≠ b → 3 ≤ (S ∩ G.neighborSet x).ncard) →
      ¬ ∃ c : V → Bool, ∀ x ∈ S, ∀ y ∈ S, G.Adj x y → c x ≠ c y) ∧
    (∀ (b : V → Bool) (a₀ a₁ c₀ c₁ : V), TwoCut G b a₀ a₁ c₀ c₁ →
      let A := shoreLengths G b false a₀ a₁
      let B := shoreLengths G b true c₀ c₁
      let S := linkSums A B
      (∀ s ∈ S, ∀ k : ℕ, 2 ≤ k → s+2 ≠ 2^k) ∧
      (∃ s ∈ S, ∃ k : ℕ, 2 ≤ k ∧ s = 2^k) ∧
      (∃ s ∈ S, ∃ k : ℕ, 2 ≤ k ∧ s+1 = 2^k) ∧
      (∀ (a d : ℕ) (hits : Finset (ℕ × ℕ)),
        (∀ p ∈ hits, InRun A a p.1 ∧ InRun B d p.2 ∧
          ∃ e : ℕ, 2 ≤ e ∧ p.1 + p.2 = 2^e) → hits.card ≤ 2)) := by
  refine ⟨fun _ _ _ _ hab hk hl hg => dyadic_path_fan_pairwise hf hg hab hk hl,
    hmin.prescribed_boundary_path hf, ?_, ?_⟩
  · rintro S a b hs ha hb h2 h3 ⟨c,hc⟩
    exact hmin.no_bipartite_two_terminals hf hs ha hb h2 h3 c hc
  · intro b a₀ a₁ c₀ c₁ T
    obtain ⟨hn,he,ho⟩ := T.spectrum hd hf hmin
    exact ⟨hn,he,ho,fun _ _ => InRun.two_splits hn⟩

end Erdos64
